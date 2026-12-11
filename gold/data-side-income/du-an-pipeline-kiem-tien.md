---
topic: data-side-income
sources: [turn-data-into-dollars#s0-s7, zero-to-profit-de-projects#s0-s5]
updated: 2026-12-02
---

# Dự án pipeline không tốn phí để kiếm tiền online

Hai bài Medium cùng tác giả freshhotdata (2023-05-02) đề xuất các dự án data engineering chi phí bằng 0 để bán dịch vụ hoặc dữ liệu: web scraping, làm sạch dữ liệu, báo cáo tự động, phân tích cảm xúc Twitter, dự đoán giá cổ phiếu, pipeline crypto, phân tích mạng xã hội. Mỗi dự án có danh sách công cụ và đoạn code Python mẫu (giữ nguyên như bài, kể cả chỗ lỗi). Bài không đưa con số thu nhập cụ thể cho từng dự án.

## Ý tưởng chung   ^[turn-data-into-dollars#s0-s1, zero-to-profit-de-projects#s0]

- Kỹ năng xây data pipeline có thể bán online qua các dự án không tốn phí, vừa kiếm thu nhập vừa mài kỹ năng.
- Số liệu nhu cầu bài dẫn: theo một nghiên cứu của IBM, nhu cầu data engineer dự kiến **tăng 39% tới 2026** (bài *Zero to Profit*).

## Web scraping cho nghiên cứu thị trường   ^[turn-data-into-dollars#s2, zero-to-profit-de-projects#s2]

Thu thập dữ liệu web cho khách: phân tích đối thủ, theo dõi giá, xu hướng thị trường (vd thông tin sản phẩm trên các sàn thương mại điện tử). Cần Python với Requests, Beautiful Soup, Pandas và danh sách website.

Mẫu 1 (*Turn Data into Dollars*):

```python
# Import necessary libraries
import requests
from bs4 import BeautifulSoup

# Define the web scraper function
def scrape_product_data(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    # Extract product data
    product_title = soup.find('span', {'class': 'product-title'}).text
    product_price = soup.find('span', {'class': 'price'}).text
    return {'title': product_title, 'price': product_price}
# Scrape product data from a sample e-commerce site
product_data = scrape_product_data('https://example.com/product-page')
```

Mẫu 2 (*Zero to Profit*) — kết quả tìm kiếm laptop trên Amazon, đặt User-Agent trình duyệt "để tránh bị chặn":

```python
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Define the target URL
url = 'https://www.amazon.com/s?k=laptops&ref=nb_sb_noss_2'

# Set the user agent to avoid getting blocked by Amazon
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36 Edge/16.16299'}

# Send a GET request to the target URL
response = requests.get(url, headers=headers)

# Parse the HTML content using BeautifulSoup
soup = BeautifulSoup(response.content, 'html.parser')

# Extract the laptop data
laptop_data = {'Title': [], 'Price': [], 'Rating': []}

for item in soup.find_all('div', {'class': 's-result-item'}):
    try:
        title = item.find('h2', {'class': 'a-size-mini'}).text.strip()
    except:
        title = ''
    try:
        price = item.find('span', {'class': 'a-offscreen'}).text.strip()
    except:
        price = ''
    try:
        rating = item.find('span', {'class': 'a-icon-alt'}).text.split()[0]
    except:
        rating = ''
    laptop_data['Title'].append(title)
    laptop_data['Price'].append(price)
    laptop_data['Rating'].append(rating)

# Convert the laptop data to a Pandas DataFrame
laptop_df = pd.DataFrame(laptop_data)

# Print the first 10 rows of the DataFrame
print(laptop_df.head(10))
```

Bài không bàn điều khoản sử dụng của website hay tính hợp pháp của việc scrape.

## Dịch vụ làm sạch và chuyển đổi dữ liệu   ^[turn-data-into-dollars#s3-s4]

Chất lượng dữ liệu quyết định quyết định kinh doanh; bán dịch vụ làm sạch để dữ liệu khách chính xác, nhất quán, sẵn sàng phân tích. Ví dụ pipeline xử lý dữ liệu khách hàng thô:

```python
# Import necessary libraries
import pandas as pd

# Read raw customer data
raw_data = pd.read_csv('raw_customer_data.csv')

# Define the data cleaning function
def clean_data(data):
    # Standardize formats
    data['date_of_birth'] = pd.to_datetime(data['date_of_birth'], format='%d-%m-%Y')
    data['phone_number'] = data['phone_number'].str.replace(r'\D+', '') # Remove all non-digit characters
    data['email'] = data['email'].str.lower() # Convert email addresses to lowercase

    # Remove duplicates
    data.drop_duplicates(inplace=True)

    return data

# Clean the raw customer data
cleaned_data = clean_data(raw_data)
```

- `date_of_birth` → kiểu datetime (định dạng `%d-%m-%Y`); `phone_number` bỏ mọi ký tự không phải số; `email` về chữ thường; rồi `drop_duplicates`.
- Đây chỉ là thao tác cơ bản; tùy yêu cầu khách có thể cần thêm bước.

## Báo cáo và dashboard tự động   ^[turn-data-into-dollars#s5]

Pipeline nối vào database của khách, xử lý dữ liệu bán hàng, sinh báo cáo/dashboard doanh số hằng ngày — tiết kiệm thời gian và nguồn lực cho khách.

```python
# Import necessary libraries
import pandas as pd
import plotly.express as px
import pandas as pd

# Read raw customer data
data = pd.read_csv('raw_customer_data.csv')

# Define the report generation function
def generate_report(data):
    # Process sales data
    daily_sales = data.groupby('date')['sales'].sum()

    # Create visualization
    fig = px.line(daily_sales, x=daily_sales.index, y=daily_sales.values, title='Daily Sales Report')

    return fig

# Generate the daily sales report
daily_sales_report = generate_report(sales_data)
```

Lưu ý: trong bài, code đọc vào biến `data` nhưng gọi `generate_report(sales_data)`.

## Phân tích cảm xúc Twitter real-time   ^[zero-to-profit-de-projects#s1]

Pipeline real-time xử lý tweet, chấm cảm xúc, trình bày insight về ý kiến khách hàng cho doanh nghiệp. Cần: Twitter Developer Account (miễn phí), Python với Tweepy, TextBlob, Pandas; cloud như Google Cloud hoặc AWS (có free tier).

```python
import tweepy
from textblob import TextBlob
import pandas as pd

# Set up Twitter API credentials
consumer_key = 'your_consumer_key'
consumer_secret = 'your_consumer_secret'
access_token = 'your_access_token'
access_token_secret = 'your_access_token_secret'
auth = tweepy.OAuthHandler(consumer_key, consumer_secret)
auth.set_access_token(access_token, access_token_secret)
api = tweepy.API(auth)

# Collect tweets
tweets = api.search(q='your_search_query', lang='en', count=100)

# Analyze sentiment
data = {'Tweets': [], 'Sentiment': []}
for tweet in tweets:
    analysis = TextBlob(tweet.text)
    sentiment = analysis.sentiment.polarity
    data['Tweets'].append(tweet.text)
    data['Sentiment'].append(sentiment)
df = pd.DataFrame(data)
```

## Dự đoán giá cổ phiếu   ^[zero-to-profit-de-projects#s2-s3]

Pipeline lấy dữ liệu chứng khoán, tiền xử lý, áp ML để đưa insight và dự đoán cho nhà đầu tư; bài gợi ý bán dạng dịch vụ thuê bao. Cần Pandas, Numpy, Scikit-learn, Yahoo Finance API (`yfinance`) và danh sách mã cổ phiếu. (Trong bản clip, dự án này không có heading riêng, nằm sau dự án scraping.)

```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import yfinance as yf

symbol = 'your_stock_symbol'
data = yf.download(symbol, start='your_start_date', end='your_end_date')

# Preprocess data
data['SMA'] = data['Close'].rolling(window=50).mean()
data['EMA'] = data['Close'].ewm(span=50).mean()
data['Return'] = np.log(data['Close'] / data['Close'].shift(1))
data = data.dropna()

# Prepare for prediction
X = data[['SMA', 'EMA', 'Return']].values
y = data['Close'].values
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)
```

Feature: SMA 50 phiên, EMA span 50, log return; LinearRegression trên giá `Close`, chia train/test bằng `train_test_split` với `test_size=0.2`, `random_state=42`.

## Pipeline dữ liệu crypto real-time   ^[zero-to-profit-de-projects#s4]

Thu thập, xử lý dữ liệu thị trường crypto để bán insight cho trader. Cần Requests, Pandas, `ccxt` và API dữ liệu crypto như CoinGecko hoặc CoinMarketCap.

```python
import requests
import pandas as pd
import ccxt

import requests
import pandas as pd
import ccxt

# Set up CoinGecko API credentials
cg = ccxt.coingecko()
markets = cg.load_markets()

# Get cryptocurrency market data
response = requests.get('https://api.coingecko.com/api/v3/coins/markets', params={'vs_currency': 'usd', 'order': 'market_cap_desc', 'per_page': '100', 'page': '1', 'sparkline': 'false'})
data = response.json()

# Convert data to Pandas DataFrame
cryptos = pd.DataFrame(data)

# Process data and extract relevant information
cryptos = cryptos[['name', 'symbol', 'current_price', 'market_cap', 'total_volume', 'price_change_percentage_24h']]

# Sort by market cap
cryptos = cryptos.sort_values('market_cap', ascending=False)

# Print top 10 cryptocurrencies by market cap
print(cryptos.head(10))
```

## Phân tích mạng xã hội tự động   ^[zero-to-profit-de-projects#s5]

Pipeline thu thập, xử lý, phân tích dữ liệu từ nhiều mạng xã hội để doanh nghiệp cải thiện hiện diện. Cần API của các nền tảng (Facebook, Instagram, Twitter, LinkedIn), Requests, Pandas và thư viện riêng nền tảng (vd Tweepy).

```python
import tweepy
import pandas as pd

# Set up Twitter API credentials
consumer_key = 'your_consumer_key'
consumer_secret = 'your_consumer_secret'
access_token = 'your_access_token'
access_token_secret = 'your_access_token_secret'

auth = tweepy.OAuthHandler(consumer_key, consumer_secret)
auth.set_access_token(access_token, access_token_secret)
api = tweepy.API(auth)

# Collect and process data
query = 'data engineering'
max_tweets = 1000

tweets = tweepy.Cursor(api.search_tweets,
                       q=query,
                       tweet_mode='extended',
                       lang='en').items(max_tweets)

data = pd.DataFrame(columns=['created_at', 'text', 'user_followers'])

for tweet in tweets:
    data = data.append({'created_at': tweet.created_at,
                        'text': tweet.full_text,
                        'user_followers': tweet.user.followers_count},
                       ignore_index=True)

# Analyze data
average_followers = data['user_followers'].mean()
print(f"Average number of followers for users who tweeted about {query}: {average_followers:.2f}")
```

Tính số follower trung bình của người tweet về "data engineering" (tối đa 1.000 tweet).

## Nhu cầu và cách bắt đầu   ^[turn-data-into-dollars#s6-s7]

- **Nhu cầu** (bài *Turn Data into Dollars*): Bureau of Labor Statistics Mỹ dự báo việc làm ngành máy tính và CNTT tăng **11% từ 2020 tới 2030**, khoảng **667.600** việc mới; khảo sát Stack Overflow 2021: data engineer nằm trong top 10 vai trò developer lương cao nhất, trung vị **$70.000/năm** toàn cầu.
- **5 bước bắt đầu**:
  1. Chọn ngách — ngành hoặc use case mình quan tâm và áp dụng kỹ năng hiệu quả.
  2. Phát triển kỹ năng qua dự án thực tế, công cụ mới.
  3. Xây portfolio trên website cá nhân hoặc GitHub.
  4. Quảng bá dịch vụ: sự kiện networking, mạng xã hội, nền tảng freelance.
  5. Cộng tác: cộng đồng online, meetup để học và cập nhật xu hướng.

## Liên kết
- [[#Web scraping cho nghiên cứu thị trường]] **EXAMPLE_OF** → [[#Ý tưởng chung]] — dự án không tốn phí bán được dưới dạng dịch vụ
- [[#Dịch vụ làm sạch và chuyển đổi dữ liệu]] **EXAMPLE_OF** → [[#Ý tưởng chung]] — dịch vụ chất lượng dữ liệu
- [[#Báo cáo và dashboard tự động]] **EXAMPLE_OF** → [[#Ý tưởng chung]] — pipeline báo cáo cho khách
- [[#Nhu cầu và cách bắt đầu]] **PREREQUISITE_OF** → [[#Ý tưởng chung]] — các bước trước khi bán dự án

## Key Takeaways
- Bảy dự án mẫu: scraping, làm sạch dữ liệu, báo cáo tự động, sentiment Twitter, dự đoán cổ phiếu, crypto real-time, phân tích mạng xã hội — đều chỉ cần Python và API/free tier.
- Code mẫu ở mức minh họa (có chỗ lỗi như biến `sales_data` chưa khai báo, import lặp).
- Bài không nêu thu nhập cụ thể; số liệu nhu cầu: +39% nhu cầu DE tới 2026 (IBM), +11% việc làm CNTT 2020–2030 (BLS), trung vị $70.000 (Stack Overflow 2021).

## Liên quan
- [[side-hustles-for-data-engineers]] — các dịch vụ tương ứng (market research, freelancer) kèm ngân sách và mức giá
- [[data-engineering-fundamentals/ways-to-ingest-data]] — web scraping và API là các cách ingest được sách *Fundamentals of Data Engineering* mô tả

## Nguồn
- [[turn-data-into-dollars]] (silver) — https://medium.com/@freshhotdata/turn-data-into-dollars-top-no-cost-data-engineering-projects-for-online-income-a72c00f0c080
- [[zero-to-profit-de-projects]] (silver) — https://medium.com/@freshhotdata/zero-to-profit-no-cost-data-engineering-projects-to-monetize-your-skills-dc112104f093
