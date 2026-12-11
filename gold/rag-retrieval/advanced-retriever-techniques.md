---
topic: rag-retrieval
sources: [advanced-retriever-techniques-to-improve-your-rags#s3-s11]
updated: 2026-12-09
---

# Advanced Retriever Techniques to Improve Your RAGs

Bài của Damian Gil (Towards Data Science, 2024-04-17) hướng dẫn 4 kỹ thuật retriever của LangChain để cải thiện bước Retrieval trong RAG, minh hoạ trên một RAG về review phim John Wick: Naive Retriever, Parent Document Retriever, Self Query Retriever và Contextual Compression Retriever (reranking). Bài đi từ việc dựng vector store bằng Chroma, đến cách lấy top-K, lọc theo metadata, tái xếp hạng bằng cross-encoder của Cohere, và gợi ý dùng RAGAS + LangSmith để đánh giá RAG.

## RAG và bước Retrieval   ^[advanced-retriever-techniques-to-improve-your-rags#s3]

RAG gồm ba chữ viết tắt:

- **Retrieval**: mục tiêu chính là thu thập các document/chunk liên quan nhất tới query.
- **Augmented**: tạo một prompt cấu trúc để khi gọi LLM, nó biết rõ mục đích, ngữ cảnh và cách trả lời.
- **Generation**: LLM sinh câu trả lời; khi có ngữ cảnh tốt (từ Retrieval) và chỉ dẫn rõ ràng (từ Augmented), nó tạo phản hồi giá trị cao.

Bài **chỉ tập trung vào bước Retrieval**. Ở bước này xuất hiện khái niệm **vector store** — một vector database lưu document ở dạng vector, dạng biểu diễn này đến từ transformer. Vector store càng mạnh và đầy đủ thì retriever càng chạy tốt; kích thước chunk hay embedding model quyết định RAG tốt hay kém. Bài có nói rõ: *không* bàn cách dựng vector store, chỉ bàn kỹ thuật truy xuất document liên quan.

Bốn phương pháp được học: **Naive Retriever**, **Parent Document Retriever**, **Self-Query Retriever**, **Contextual Compression Retriever (Reranking)**. Mã nguồn và dữ liệu của bài nằm trong kho GitHub của tác giả.

## Dựng vector store với dữ liệu John Wick   ^[advanced-retriever-techniques-to-improve-your-rags#s4]

Use case của bài là một RAG về review phim John Wick. Nguồn dữ liệu là các file CSV, mỗi file tương ứng với review của một phim trong loạt phim. Trường **Review** là mục tiêu của retriever; các trường còn lại được lưu làm metadata. Notebook Jupyter chịu trách nhiệm dựng vector store nằm trong kho GitHub, tên file `0__create_vectore_db.ipynb`.

Đọc từng file CSV và đổi mỗi dòng thành định dạng `Document`:

```python
from langchain_community.document_loaders.csv_loader import CSVLoader
from datetime import datetime, timedelta

documents = []

for i in range(1, 4):
  loader = CSVLoader(
    encoding="utf8",
    file_path=f"data/john_wick_{i}.csv",
    metadata_columns=["Review_Date", "Review_Title", "Review_Url", "Author", "Rating"]
  )

  movie_docs = loader.load()
  for doc in movie_docs:

    # We add metadate about the number of the movi
    doc.metadata["Movie_Title"] = f"John Wick {i}"

    # convert "Rating" to an `int`, if no rating is provided - None
    doc.metadata["Rating"] = int(doc.metadata["Rating"]) if doc.metadata["Rating"] else 5

  documents.extend(movie_docs)
```

In ra phần tử đầu tiên để xem định dạng `Document`:

```python
print(documents[0])

Document(page_content=": 0nReview: The best way I can describe John Wick is to picture Taken but instead of Liam Neeson it's Keanu Reeves and instead of his daughter it's his dog. That's essentially the plot of the movie. John Wick (Reeves) is out to seek revenge on the people who took something he loved from him. It's a beautifully simple premise for an action movie - when action movies get convoluted, they get bad i.e. A Good Day to Die Hard. John Wick gives the viewers what they want: Awesome action, stylish stunts, kinetic chaos, and a relatable hero to tie it all together. John Wick succeeds in its simplicity.", metadata={'source': 'data/john_wick_1.csv', 'row': 0, 'Review_Date': '6 May 2015', 'Review_Title': ' Kinetic, concise, and stylish; John Wick kicks ass.n', 'Review_Url': '/review/rw3233896/?ref_=tt_urv', 'Author': 'lnvicta', 'Rating': 8, 'Movie_Title': 'John Wick 1', 'last_accessed_at': datetime.datetime(2024, 4, 8, 11, 49, 47, 92560)})
```

`page_content` là nội dung review; `metadata` gồm `source`, `row`, `Review_Date`, `Review_Title`, `Review_Url`, `Author`, `Rating` (đã đổi về `int`) và `Movie_Title`.

Vector store dựng cục bộ bằng **Chroma**, kèm embedding model để đổi document thành vector:

```python
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_KEY')

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

db = Chroma.from_documents(documents=documents, embedding=embeddings, collection_name="doc_jonhWick", persist_directory="./jonhWick_db")
```

Bước này tạo database cục bộ tên `JonhWick_db`, nơi retriever lấy document liên quan về query của người dùng.

## Naive Retriever   ^[advanced-retriever-techniques-to-improve-your-rags#s5]

Phương pháp đơn giản nhất: nhúng query bằng **cùng transformer** đã dựng vector store, lấy vector của query, tính similarity (cosine, distance...) với các chunk và lấy **top K** document gần/ghép nhất.

Đọc lại database:

```python
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_KEY')

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

vectordb= Chroma(persist_directory="./jonhWick_db", 
                  embedding_function=embeddings, 
                  collection_name="doc_jonhWick")pyth
```

Tạo retriever, cấu hình cách tính similarity và các tham số khác:

```python
# Specifying top k
naive_retriever = vectordb.as_retriever(search_kwargs={ "k" : 10})

# Similarity score threshold retrieval
# naive_retriever = db.as_retriever(search_kwargs={"score_threshold": 0.8}, search_type="similarity_score_threshold")

# Maximum marginal relevance retrieval
# naive_retriever = db.as_retriever(search_type="mmr")
```

Có ba lựa chọn được chú thích trong code: lấy top `k`, lọc theo `score_threshold` 0.8, hoặc dùng MMR.

Để xem retriever hoạt động, bài lắp thêm hai bước còn lại của RAG. **Augmented**:

```python
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

# Augmented
TEMPLATE = """
You are happy assistant. Use the context provided below to answer the question.

If you do not know the answer, or are unsure, say you don't know.

Query:
{question}

Context:
{context}
"""

rag_prompt = ChatPromptTemplate.from_template(TEMPLATE)

# Generation
chat_model = ChatOpenAI()
```

Rồi dựng chuỗi RAG bằng ngôn ngữ tạo chain của LangChain, **LCEL (LangChain Expression Language)**:

```python
from langchain_core.runnables import RunnablePassthrough, RunnableParallel
from operator import itemgetter
from langchain_core.output_parsers import StrOutputParser

setup_and_retrieval = RunnableParallel({"question": RunnablePassthrough(), "context": naive_retriever })
output_parser = StrOutputParser()

naive_retrieval_chain = setup_and_retrieval 
                        | rag_prompt 
                        | chat_model 
                        | output_parser

naive_retrieval_chain.invoke( "Did people generally like John Wick?")

# response: 'Yes, people generally liked John Wick.'
```

## Parent Document Retriever   ^[advanced-retriever-techniques-to-improve-your-rags#s6]

Ví dụ động lực: một RAG nhận diện bệnh từ triệu chứng. Với Naive RAG, có thể lấy về một loạt bệnh chỉ trùng một hoặc hai triệu chứng, khiến công cụ khó tin.

Ý tưởng là cắt chunk lớn (**parent chunk**) thành các chunk nhỏ hơn (**child chunk**). Chunk nhỏ có thông tin tập trung nên giá trị thông tin không bị pha loãng giữa các đoạn. Nhưng có mâu thuẫn:

- Muốn chính xác trong tìm document liên quan thì phải chia **chunk nhỏ**.
- Muốn LLM có ngữ cảnh tốt thì cần **chunk lớn**.

Parent Document Retriever giải bằng cách chỉ nhúng **child chunk** vào vector store, còn **parent chunk** lưu trong bộ nhớ (không cần vector representation); tìm top K child rồi trả về parent tương ứng.

Bốn bước:

1. Lấy document và tạo các parent chunk.
2. Split mỗi parent chunk thành child chunk.
3. Lưu child chunk (vector representation) vào vector store.
4. Lưu parent chunk trong bộ nhớ.

Vì dữ liệu đến từ CSV và mỗi dòng đã là một chunk, bài không cần bước split parent. Code:

```python
from langchain.retrievers import ParentDocumentRetriever
from langchain.storage import InMemoryStore
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

# documents = Read csv files. Check jupyter notebook for more details

parent_docs = documents

# Embedding Model
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# Splitters
child_splitter = RecursiveCharacterTextSplitter(chunk_size=200)
# We don't need a parent splitter because the data cames from CSV file, and each row is a parent doc.
# parent_splitter = RecursiveCharacterTextSplitter(chunk_size=800)

# Stores
store = InMemoryStore()
vectorstore = Chroma(embedding_function=embeddings, collection_name="fullDoc", persist_directory="./JohnWick_db_parentsRD")

parent_document_retriever = ParentDocumentRetriever(
    vectorstore=vectorstore,
    docstore=store,
    child_splitter=child_splitter,
    # parent_splitter =parent_splitter
)
```

Số child chunk trong vector store phải nhiều hơn số parent chunk lưu trong bộ nhớ:

```python
print(f"Number of parent chunks  is: {len(list(store.yield_keys()))}")

print(f"Number of child chunks is: {len(parent_document_retriever.vectorstore.get()['ids'])}")

'''
Number of parent chunks  is: 75
Number of child chunks is: 3701
'''
```

Chuỗi RAG dựng y hệt Naive Retriever, chỉ khác là biến `setup_and_retrieval` dùng `parent_document_retriever` thay vì `naive_retriever`:

```python
setup_and_retrieval = RunnableParallel({"question": RunnablePassthrough(), "context": parent_document_retriever })
output_parser = StrOutputParser()

parent_retrieval_chain = setup_and_retrieval | rag_prompt | chat_model | output_parser
```

## Self Query Retriever   ^[advanced-retriever-techniques-to-improve-your-rags#s7]

Đây được bài đánh giá là một trong các phương pháp tối ưu nhất. Đặc điểm chính: **tìm kiếm trong vector store có áp dụng filter theo metadata**.

Với Naive retrieval, tính similarity của *mọi* chunk trong vector database với query; chunk càng nhiều thì phép tính càng nhiều. Nếu lọc trước theo metadata, rồi mới tính similarity trên các chunk thỏa điều kiện, thì chi phí tính toán và thời gian giảm đáng kể.

Ví dụ: vector database lưu nhiều trải nghiệm/giải trí (lớp lướt sóng, zip line, route ẩm thực...); description của experience được nhúng; mỗi offer có 3 metadata là **Date**, **price**, **place**. User tìm một trải nghiệm thiên nhiên, cho cả gia đình, an toàn, giá dưới $50 và ở California. Không nên trả về hoạt động không đúng giá hoặc địa điểm, nên không cần tính similarity với những chunk đó.

Kỹ thuật gồm hai bước: **Query Constructor** và **Query Translater**.

### Query Constructor   ^[advanced-retriever-techniques-to-improve-your-rags#s8]

Mục tiêu bước này là **tạo ra query và filter phù hợp theo đầu vào của user**. Một LLM quyết định áp dụng filter nào và khi nào; trước đó cần giải thích metadata là gì và mỗi metadata nghĩa là gì. Prompt phải chứa 3 phần:

- **Context**: tính cách, cách hành xử, định dạng đầu ra...
- **Metadata**: thông tin về metadata có sẵn.
- **Query**: câu hỏi/đầu vào của user.

Đầu ra của LLM không thể nhập thẳng vào database, nên cần đến Query Translater.

### Query Translater   ^[advanced-retriever-techniques-to-improve-your-rags#s9]

Query Translater dịch **đầu ra của LLM (Query Constructor) sang định dạng phù hợp để truy vấn**. Tuỳ vector database dùng translator nào; bài dùng Chroma nên dùng translator của Chroma, `ChromaTranslator` (LangChain có translator cho hầu hết các database).

Luồng: query của user → prompt chứa 3 trường → LLM trả về 2 trường **Query** và **Filter** → translator dịch sang định dạng Chroma → truy vấn và trả document liên quan. Query của user không nhất thiết giống query vào database: LLM dựa vào metadata có sẵn và câu hỏi, phát hiện có thể tạo filter với metadata **Rating**, đồng thời tạo một query mới từ query của user.

Định nghĩa metadata bằng `AttributeInfo`:

```python
from langchain.chains.query_constructor.base import AttributeInfo
from langchain.retrievers.self_query.base import SelfQueryRetriever
from langchain_openai import ChatOpenAI
from langchain.retrievers.self_query.chroma import ChromaTranslator

metadata_field_info = [
    AttributeInfo(
        name="Movie_Title",
        description="The title of the movie",
        type="string",
    ),
    AttributeInfo(
        name="Review_Date",
        description="The date of the review",
        type="string",
    ),
    AttributeInfo(
        name="Review_Title",
        description="The title of the review",
        type="string",
    ),
    AttributeInfo(
        name="Review_Url",
        description="The URL of the review",
        type="string",
    ),
    AttributeInfo(
        name="Author",
        description="The author of the review",
        type="string",
    ),
    AttributeInfo(
        name="Rating",
        description="A 1 to 10 rating for the movie",
        type="integer",
    )
]
```

Để định nghĩa retriever, bài cần chỉ rõ: LLM dùng, embedding model, vector base, mô tả nội dung document, mô tả metadata, và Query translator muốn dùng. Code:

```python
document_content_desription = "A review of the Jonh Wick movie."
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
chat_model = ChatOpenAI()

self_query_retriever = SelfQueryRetriever.from_llm(
    llm=ChatOpenAI(temperature=0),
    vectorstore =vectordb,
    document_contents = document_content_desription,
    metadata_field_info =metadata_field_info,
    verbose = True,
    structured_query_translator = ChromaTranslator()
)
```

Ví dụ so sánh: cùng câu hỏi "Make a summary of the reviews that talk about John Wick 3 and have a score higher than 7". Naive trả về "I don't know the answer." còn self query trả về một đoạn tóm tắt:

```python
Question = "Make a summary of the reviews that talk about John Wick 3 and have a score higher than 7"
response = naive_retrieval_chain.invoke(Question)
print(response)

'''
I don't know the answer.
'''
------------------------------------------------------------------------

response = self_retrieval_chain.invoke(Question)
print(response)

'''
John Wick: Chapter 3 - Parabellum is quite literally 
about consequences, dealing with the fallout of John's...
'''
```

## Contextual Compression Retriever (Reranking)   ^[advanced-retriever-techniques-to-improve-your-rags#s10]

Hai chỉ số mâu thuẫn:

- **Context Windows**: document lấy càng nhiều, LLM có càng nhiều thông tin để trả lời tốt.
- **Recall**: document lấy càng nhiều, xác suất nhận chunk không liên quan càng lớn, nên recall tăng — điều không tốt.

Kỹ thuật này tập trung vào reranking và gồm hai bước:

- **Step 1**: lấy một lượng document liên quan dựa trên input/câu hỏi, thường là top K. Dùng **Bi-Encoder**: nhúng document, nhúng query, tính similarity với metric tùy chọn.
- **Step 2**: tính lại document nào thực sự liên quan, loại dần document không hữu ích (**compression**). Dùng **reranking model / cross-encoder**.

Cross-encoder nhận **hai document/văn bản** làm đầu vào và trả về similarity score giữa cặp; nếu một đầu vào là query và đầu kia là chunk, thì tính similarity giữa query và chunk. Kết quả của cross-encoder đáng tin hơn Bi-encoder. Nhưng nếu áp trực tiếp lên mọi chunk thì đắt về thời gian, tiền và tính toán, nên bài chỉ áp dụng cho top K chunk: lọc trước các chunk gần nhất rồi mới chạy reranking model K lần.

Cross-encoder models mã nguồn mở có trên HuggingFace; bài dùng model do công ty **Cohere** cung cấp.

Năm bước trong hình minh hoạ:

1. Query được nhúng vector bằng transformer và đưa vào vector base.
2. Lấy các document giống nhất với query từ database, có thể dùng retriever nào cũng được.
3. Dùng Cohere cross-encoder; trong hình gọi tổng cộng 4 lần, mỗi lần input là query và một document/chunk.
4. Nhận 4 giá trị similarity (trong khoảng 0 đến 1); chunk số 1 lấy được ở bước trước sau reranking xuống vị trí thứ 4.
5. Lấy 3 chunk đầu vào context.

Về chi phí: cross-encoder áp trực tiếp nghĩa là mỗi query mới phải tính similarity của query với **mọi** document, rất không tối ưu; Bi-Encoder thì vector representation của document không đổi giữa các query. Kết hợp hai phương pháp này cho RAG tốt hơn, gọi là **Contextual Compression with reranking**.

Code: retriever nền là Naive Retriever:

```python
naive_retriever = vectordb.as_retriever(search_kwargs={ "k" : 10})
```

```python
from langchain_cohere import CohereRerank

os.environ["COHERE_API_KEY"] = "YOUR API KEY FROM COHERE"

compressor = CohereRerank(top_n=3)
```

```python
from langchain.retrievers.contextual_compression import ContextualCompressionRetriever

compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor, 
    base_retriever=naive_retriever
)
```

Kết quả: Naive trả về top 10 chunk/document; sau reranking lấy 3 document/chunk liên quan nhất. Document số 16 — ở **vị trí thứ 3** trong retriever đầu — sau reranking **thành vị trí thứ 1**.

## Kết luận   ^[advanced-retriever-techniques-to-improve-your-rags#s11]

Tuỳ đặc điểm của ca muốn áp dụng RAG mà chọn một phương pháp retriever. Nếu không biết dùng retriever nào, có các thư viện để đánh giá RAG; bài gợi ý **RAGAS** kết hợp **LangSmith**.

## Liên kết
- [[#Dựng vector store với dữ liệu John Wick]] **PREREQUISITE_OF** → [[#Naive Retriever]] — vector store là nền để mọi retriever truy vấn document
- [[#Dựng vector store với dữ liệu John Wick]] **USES** → [[#RAG và bước Retrieval]] — vector store được giới thiệu trong bước Retrieval
- [[#Naive Retriever]] **CONTRASTS_WITH** → [[#Parent Document Retriever]] — hai cách lấy chunk: top-K trực tiếp so với tìm child rồi trả parent
- [[#Query Constructor]] **DETAILS** → [[#Self Query Retriever]] — bước 1 của Self Query Retriever
- [[#Query Translater]] **DETAILS** → [[#Self Query Retriever]] — bước 2 của Self Query Retriever
- [[#Query Translater]] **USES** → [[#Query Constructor]] — translator dịch đầu ra Query + Filter của Query Constructor
- [[#Contextual Compression Retriever (Reranking)]] **CONTRASTS_WITH** → [[#Naive Retriever]] — thêm bước reranking bằng cross-encoder sau khi lấy top K
- [[#Kết luận]] **DETAILS** → [[#RAG và bước Retrieval]] — tổng kết cách chọn retriever và đánh giá RAG

## Key Takeaways
- RAG = Retrieval + Augmented + Generation; bài chỉ tập trung vào Retrieval và các retriever của LangChain.
- Naive Retriever nhúng query bằng cùng transformer, tính cosine/distance và lấy top K.
- Parent Document Retriever nhúng child chunk, lưu parent chunk trong bộ nhớ, tìm top K child rồi trả parent.
- Self Query Retriever dùng LLM (Query Constructor) tạo query + filter theo metadata, rồi Query Translater (ChromaTranslator) dịch sang định dạng database.
- Contextual Compression (reranking) dùng Bi-Encoder lấy top K rồi cross-encoder (Cohere) chấm lại, giữ lại các chunk tốt nhất.
- Đánh giá RAG bằng RAGAS kết hợp LangSmith.

## Liên quan
- [[graphrag-tong-quan]] — GraphRAG là nhánh retrieval tổ chức dữ liệu thành knowledge graph rồi đưa subgraph vào prompt; bài này là retriever trên vector store.

## Nguồn
- [[advanced-retriever-techniques-to-improve-your-rags]] (silver) — https://towardsdatascience.com/advanced-retriever-techniques-to-improve-your-rags-1fac2b86dd61/
