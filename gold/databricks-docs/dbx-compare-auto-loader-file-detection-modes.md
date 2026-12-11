---
topic: databricks-docs
sources: [dbxdoc-compare-auto-loader-file-detection-modes#s0-s3]
updated: 2026-11-30
---

# Compare Auto Loader file detection modes

Trang tài liệu chính thức Databricks (AWS): Compare directory listing and file notification modes for Auto Loader. Bài giữ nguyên nội dung gốc (tiếng Anh) của 4 mục, gồm 0 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Auto Loader: schema enforcement/evolution, directory listing vs file notification" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-compare-auto-loader-file-detection-modes#s0]

Auto Loader supports two modes for detecting new files: directory listing and file notification. You can switch file discovery modes across stream restarts and still obtain exactly-once data processing guarantees.

> [!note]
> Auto Loader does not guarantee the order in which files are discovered or processed, regardless of file detection mode. Design your pipelines to handle out-of-order file arrivals. For guidance, see [Handle out-of-order data](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/#handle-out-of-order-data).

## Directory listing mode   ^[dbxdoc-compare-auto-loader-file-detection-modes#s1]

Auto Loader uses directory listing mode by default. In directory listing mode, Auto Loader identifies new files by listing the input directory. Directory listing mode allows you to quickly start Auto Loader streams without any permission configurations other than access to your data on cloud storage.

In Databricks Runtime 9.1 and above, Auto Loader can automatically detect whether files are arriving with lexical ordering to your cloud storage and significantly reduce the amount of API calls needed to detect new files. See [Configure Auto Loader streams in directory listing mode](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/directory-listing-mode) for more details.

## File notification mode (recommended)   ^[dbxdoc-compare-auto-loader-file-detection-modes#s2]

File notification mode leverages file notification and queue services in your cloud infrastructure account. Auto Loader can automatically set up a notification service and queue service that subscribe to file events from the input directory. If you enable [file events](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/manage-external-locations#file-events) on the external location that contains the files in question, you do not need to provide additional permissions when you set up the Auto Loader stream.

File notification mode with file events is more performant and scalable than directory listing. Databricks recommends file notification mode using file events instead of directory listing mode for most workloads. If you are using Auto Loader in directory listing mode today, Databricks recommends that you migrate to file notification mode using file events to see significant performance improvements. See [Configure Auto Loader streams in file notification mode](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/file-notification-mode).

## Cloud storage supported by modes   ^[dbxdoc-compare-auto-loader-file-detection-modes#s3]

This table lists supported compute for each file detection mode, by cloud storage provider.

If you migrate from an external location or a DBFS mount to a Unity Catalog volume, Auto Loader continues to provide exactly-once guarantees.

| Cloud storage | Directory listing | File notifications without file events | File notifications with file events |
| --- | --- | --- | --- |
| AWS S3 | All versions | All versions | Databricks Runtime 14.3 LTS and above |
| ADLS | All versions | All versions | Databricks Runtime 14.3 LTS and above |
| GCS | All versions | All versions | Databricks Runtime 14.3 LTS and above |
| Azure Blob Storage | All versions | All versions | Unsupported |
| DBFS | All versions | For mount points only | Databricks Runtime 14.3 LTS and above, if the [DBFS mount point has an external location defined in Unity Catalog](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/external-locations-dbfs-root) |
| Unity Catalog volume | Databricks Runtime 13.3 LTS and above | Unsupported | Databricks Runtime 14.3 LTS and above |

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-what-is-auto-loader]] — trang gốc có link tới trang *What is Auto Loader?*
- [[dbx-configure-auto-loader-streams-in-directory-listing-mode]] — trang gốc có link tới trang *Configure Auto Loader streams in directory listing mode*
- [[dbx-manage-external-locations]] — trang gốc có link tới trang *Manage external locations*
- [[dbx-configure-auto-loader-streams-in-file-notification-mode]] — trang gốc có link tới trang *Configure Auto Loader streams in file notification mode*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-compare-auto-loader-file-detection-modes]] (silver) — https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/file-detection-modes
