"""
Lọc các link docs (kết quả của crawl_links.py) liên quan tới từng mục tiêu trong
đề cương Databricks Certified Data Engineer Associate (exam guide 6/8/2026, 7 phần).

Mỗi mục tiêu có một danh sách regex trên path (sau /aws/en/). Mặc định regex được neo
cả hai đầu (^...$); viết thêm '(/.*)?' để lấy cả trang con.

Cách dùng:
    python map_exam_links.py                       # đọc output/pages.csv
    python map_exam_links.py --crawl output --out de_associate
Kết quả: de_associate_links.md (theo phần > mục tiêu) và de_associate_links.csv
"""
import argparse
import csv
import os
import re
import sys

BASE = "https://docs.databricks.com/aws/en/"
SUB = "(/.*)?"            # kèm trang con
L = "sql/language-manual/"
PR = "pyspark/reference/"

EXAM = [
    ("1. Databricks Intelligence Platform", "6%", [
        ("Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog", [
            "introduction", "getting-started/(concepts|architecture|high-level-architecture)",
            "lakehouse-architecture", "lakehouse-architecture/(scope|guiding-principles|reference)",
            "delta", "delta/(tutorial|best-practices)", "tables/(table-overview|tables-concepts|history)",
            "data-governance", "data-governance/unity-catalog", "data-governance/unity-catalog/(get-started|securable-objects|best-practices)",
        ]),
        ("Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload", [
            "compute", "compute/(choose-compute|use-compute|configure|cluster-config-best-practices|standard-overview|dedicated-overview|standard-limitations|dedicated-limitations|photon|pools|pool-best-practices)",
            "compute/serverless", "compute/serverless/(best-practices|limitations|performance-modes)",
            "compute/sql-warehouse", "compute/sql-warehouse/(warehouse-types|warehouse-behavior|create)",
            "jobs/(compute|run-serverless-jobs|run-classic-jobs)", "ldp/(serverless|configure-compute)",
        ]),
    ]),
    ("2. Data Ingestion and Loading", "21%", [
        ("Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors", [
            "ingestion", "ingestion/overview", "ingestion/file", "ingestion/create-or-modify-table",
            "data-engineering/(batch-vs-streaming|choose-etl-approach|concepts)",
            "ingestion/lakeflow-connect", "ingestion/lakeflow-connect/common-patterns", "connect/managed-ingestion",
            "structured-streaming/(concepts|tutorial|triggers|delta-lake)",
        ]),
        ("COPY INTO load incremental từ cloud object storage vào bảng UC", [
            "ingestion/cloud-object-storage", "ingestion/cloud-object-storage/onboard-data",
            "ingestion/cloud-object-storage/copy-into" + SUB, L + "delta-copy-into",
            "connect/unity-catalog/cloud-storage", "connect/unity-catalog/cloud-storage/(manage-external-locations|manage-storage-credentials|s3)",
        ]),
        ("Auto Loader: schema enforcement/evolution, directory listing vs file notification", [
            "ingestion/cloud-object-storage/auto-loader" + SUB,
            "tables/(schema-enforcement|update-schema)", "data-engineering/schema-evolution",
        ]),
        ("Cấu hình Lakeflow Connect ingest từ nguồn doanh nghiệp vào bảng UC", [
            "ingestion/lakeflow-connect/(faq|full-refresh|column-selection|clustering|monitor-costs|cdc-data-freshness)",
            "getting-started/starter-journey/access-your-data/managed-connectors" + SUB,
            "connect/uc-connections",
        ]),
        ("JDBC/ODBC hoặc REST client trong notebook, điều phối bằng Lakeflow Jobs", [
            "connect/(jdbc-connection|spark-data-sources)", "ldp/api-ingestion",
            "query-federation", "connect/external-systems" + SUB,
        ]),
        ("Chọn Auto Loader / Lakeflow Connect / partner connectors theo yêu cầu", [
            "ingestion/cloud-object-storage/auto-loader/(patterns|best-practices)",
            "partner-connect", "partner-connect/ingestion",
        ]),
        ("Ingest dữ liệu bán cấu trúc / phi cấu trúc (JSON, nested) vào Delta UC", [
            "semi-structured/(json|complex-types|variant|higher-order-functions)", "ingestion/variant",
            "query/formats/json", "tables/features/variant", "ldp/from-json-schema-evolution",
        ]),
    ]),
    ("3. Data Transformation and Modeling", "22%", [
        ("Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL)", [
            "getting-started/(etl-quick-start|dataframes)", "pyspark/basics", "transform", "transform/validate",
            PR + "classes/dataframe/(dropna|fillna|na)", PR + "classes/column/(cast|try_cast)",
            PR + "functions/(coalesce|to_date|to_timestamp|cast)",
        ]),
        ("Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all", [
            "transform/(join|optimize-joins)", PR + "classes/dataframe/(join|crossJoin|union|unionAll|unionByName)",
            PR + "functions/broadcast", L + "sql-ref-syntax-qry-select-(join|setops)",
        ]),
        ("Thao tác cột/dòng: thêm, xoá, tách, đổi tên, filter, explode", [
            PR + "classes/dataframe/(withColumn|withColumns|drop|withColumnRenamed|withColumnsRenamed|filter|where|select)",
            PR + "functions/(explode|explode_outer|posexplode|split|filter)",
        ]),
        ("Khử trùng lặp và tổng hợp: count, approx count distinct, mean, summary", [
            "transform/aggregation", PR + "classes/dataframe/(dropDuplicates|distinct|groupBy|agg|count|describe|summary)",
            PR + "classes/groupeddata/(agg|count|mean)", PR + "functions/(approx_count_distinct|count|count_distinct|mean|avg)",
        ]),
        ("Tuning cơ bản: shuffle.partitions, default.parallelism, memory, autoBroadcastJoinThreshold", [
            "spark/conf", "optimizations", "optimizations/aqe", "compute/configure",
        ]),
        ("Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table", [
            "data-engineering/tables-views", "views", "views/create-views", "ldp/concepts" + SUB,
            "transform/data-modeling", L + "sql-ref-syntax-ddl-create-(view|materialized-view|streaming-table|table|table-using)",
            "tables/temporary-tables",
        ]),
        ("Data quality và rule validate cho Silver/Gold", [
            "ldp/(expectations|expectation-patterns)", "ldp/developer/ldp-python-ref-expectations",
            "tables/constraints", "data-governance/unity-catalog/data-quality-monitoring",
        ]),
    ]),
    ("4. Working with Lakeflow Jobs", "16%", [
        ("Control flow: retry, task điều kiện (branching, looping)", [
            "jobs/(control-flow|run-if|repair-job-failures)", "jobs/tasks/(if-else|for-each|run-job)", "jobs/task-values",
        ]),
        ("Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG", [
            "jobs", "jobs/(jobs-quickstart|configure-job|configure-task|parameters|job-parameters|task-parameters|dynamic-value-references)",
            "jobs/tasks/(notebook|sql|dashboard|pipeline|python-script)", "ldp/workflows",
        ]),
        ("Lập lịch với trigger: scheduled, file arrival, table update", [
            "jobs/(triggers|scheduled|file-arrival-triggers|trigger-table-update|continuous|job-completion-triggers)",
        ]),
        ("Chọn trigger theo thời gian hay theo dữ liệu", [
            "jobs/(automate|how-to/create-recurring-job)",
        ]),
    ]),
    ("5. Implementing CI/CD", "10%", [
        ("Git folders: branch, commit, push, pull request trong workspace UI", [
            "repos", "repos/(git-folders-concepts|git-operations-with-repos|repos-setup|ci-cd|limits|errors-troubleshooting)", "jobs/git",
        ]),
        ("Variables và overrides của Declarative Automation Bundles theo môi trường", [
            "dev-tools/bundles/(variables|overrides|deployment-modes|settings|run-as)",
        ]),
        ("Deploy bundle: jobs, pipelines, asset qua các môi trường", [
            "dev-tools/bundles", "dev-tools/bundles/(resources|jobs-tutorial|pipelines-tutorial|deployments|templates|examples|workspace|workspace-deploy)",
            "ldp/convert-to-dab",
        ]),
        ("Databricks CLI: validate, deploy, quản lý bundle trong CI/CD", [
            "dev-tools/cli", "dev-tools/cli/(bundle-commands|install|authentication|tutorial)",
            "dev-tools/ci-cd" + SUB,
        ]),
    ]),
    ("6. Troubleshooting, Monitoring, and Optimization", "10%", [
        ("Run history Lakeflow Jobs, so với baseline", [
            "jobs/(monitor|diagnose-job-performance)",
        ]),
        ("Sức khoẻ pipeline trên Jobs UI: trạng thái, DAG, thời gian chạy, tỷ lệ lỗi", [
            "jobs/(jobs-health|notifications)", "ldp/(monitoring-ui|observability)",
        ]),
        ("Bottleneck Spark UI: skew, shuffle, spill", [
            "optimizations/spark-ui-guide" + SUB, "compute/troubleshooting/debugging-spark-ui", "compute/cluster-metrics",
        ]),
        ("Liquid Clustering và predictive optimization", [
            "tables/clustering", "optimizations/predictive-optimization", "tables/operations/(optimize|vacuum)", "tables/data-skipping",
        ]),
        ("Lỗi khởi động cluster, xung đột thư viện, out-of-memory", [
            "compute/troubleshooting", "compute/troubleshooting/cluster-error-codes",
            "libraries", "libraries/(cluster-libraries|notebooks-python-libraries)", "compute/serverless/dependencies",
        ]),
    ]),
    ("7. Governance and Security", "15%", [
        ("Managed vs external table trong UC: tạo, sửa, xoá, chuyển đổi", [
            "tables/(managed|external|convert-to-managed|convert-foreign-external)", "tables/operations/drop-table",
            "data-governance/unity-catalog/managed-versus-external", L + "sql-ref-syntax-ddl-(alter-table|drop-table)",
        ]),
        ("Quyền GRANT / REVOKE / DENY theo principal và cấp phân quyền", [
            "data-governance/unity-catalog/(access-control|manage-privileges)" + SUB,
            L + "security-(grant|revoke|deny)", L + "sql-ref-privileges",
        ]),
        ("Column masking và row-level security", [
            "data-governance/unity-catalog/filters-and-masks" + SUB, "views/dynamic",
            L + "sql-ref-syntax-ddl-(row-filter|column-mask)", L + "functions/is_account_group_member",
        ]),
        ("ABAC policy của Unity Catalog", [
            "data-governance/unity-catalog/abac" + SUB, L + "sql-ref-syntax-ddl-create-policy",
        ]),
    ]),
]


def load_pages(crawl_dir):
    """Trang đã fetch thành công (status 200) -> title."""
    pages = {}
    with open(os.path.join(crawl_dir, "pages.csv"), encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["status"] == "200" and row["url"].startswith(BASE):
                pages[row["url"][len(BASE):]] = row["title"].replace(" | Databricks on AWS", "")
    return pages


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except AttributeError:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--crawl", default="output")
    ap.add_argument("--out", default="de_associate")
    a = ap.parse_args()

    pages = load_pages(a.crawl)
    paths = sorted(pages)
    rows, md = [], [
        "# Databricks Certified Data Engineer Associate — link docs theo đề cương",
        "",
        "Đề cương: exam guide cập nhật 6/8/2026 (7 phần). Link lấy từ crawl `docs.databricks.com/aws/en` "
        f"({len(pages)} trang tải được), chỉ giữ trang còn sống (HTTP 200).",
        "",
    ]
    claimed = set()
    for section, weight, objectives in EXAM:
        md += [f"## {section} ({weight})", ""]
        for obj, patterns in objectives:
            hits = []
            for pat in patterns:
                rx = re.compile("^(" + pat + ")$")
                for p in paths:
                    if rx.match(p) and p not in hits:
                        hits.append(p)
            missing = [pat for pat in patterns if not any(re.match("^(" + pat + ")$", p) for p in paths)]
            md += [f"### {obj}", ""]
            for p in hits:
                md.append(f"- [{pages[p] or p}]({BASE}{p})")
                rows.append([section, obj, pages[p], BASE + p])
                claimed.add(p)
            if missing:
                print(f"[warn] không thấy trang cho pattern: {missing} ({obj})", file=sys.stderr)
            md.append("")
    with open(a.out + "_links.md", "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    with open(a.out + "_links.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["section", "objective", "title", "url"])
        w.writerows(rows)
    print(f"{len(rows)} link ({len(claimed)} trang duy nhất) -> {a.out}_links.md / .csv")


if __name__ == "__main__":
    main()
