---
doc_id: one-call-api-4-0
title: "One Call API 4.0"
bronze: "bronze/openweathermap/One Call API 4.0.md"
bronze_sha1: 27e3b8ae1e6a
source_url: https://openweathermap.org/api/one-call-4?collection=one_call_api
doc_type: article
topic: openweathermap-api
topics_secondary: []
language: en
indexed: 2026-12-07
---

# One Call API 4.0

Tài liệu API chính thức của OpenWeather cho One Call API, endpoint version 4.0: thời tiết hiện tại, các timeline 1 phút / 15 phút / 1 giờ / 1 ngày, chi tiết cảnh báo thời tiết theo ID. Trang mô tả cách phân trang theo timeline (`start`, `next`, `prev`), giới hạn bản ghi mỗi endpoint, tham số, field phản hồi, đơn vị đo, ngôn ngữ, nguồn cảnh báo quốc gia và cấu trúc lỗi.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (mở đầu) | L13-14 | prose | Dòng nhãn "One Call API®, endpoint version 4.0". | [[owm-one-call-api-4-0#Tổng quan sản phẩm]] |
| s1 | Product concept | L15-34 | prose | One Call API là API thời tiết hợp nhất theo lat/lon; bản 4.0 có 6 endpoint, dựa trên mô hình OWHL, cập nhật mỗi 10 phút (khuyến nghị gọi mỗi 10 phút); chỉ có trong subscription "One Call API" với 1.000 call/ngày miễn phí, trả theo số call vượt; giới thiệu phân trang. | [[owm-one-call-api-4-0#Tổng quan sản phẩm]] |
| s2 | How pagination works | L35-40 | list | 3 bước phân trang: gửi request, nhận dữ liệu kèm `next`/`prev` nếu còn dữ liệu, gọi URL trong `next`/`prev`. | [[owm-one-call-api-4-0#Phân trang và giới hạn bản ghi]] |
| s3 | Example of API response | L41-65 | code:text | Ví dụ JSON phản hồi timeline 1 ngày với `lat`, `lon`, `timezone`, `timezone_offset`, mảng `data` (`dt`, `sunrise`, `sunset`, `moonrise`, `moonset`, `moon_phase`) và URL `prev`/`next`. | [[owm-one-call-api-4-0#Phân trang và giới hạn bản ghi]] |
| s4 | Example of API response › Pagination parameters | L66-77 | prose, table | Phân trang theo timeline; bảng 3 tham số `start` (mặc định giờ UTC hiện tại), `next`, `prev`; mỗi endpoint có số bản ghi tối đa cố định. | [[owm-one-call-api-4-0#Phân trang và giới hạn bản ghi]] |
| s5 | Example of API response › Response record limits | L78-91 | prose | Vượt giới hạn thì phản hồi có `next`/`prev`; mỗi request phân trang tính là một API call riêng; mở đầu endpoint Current weather (các tham số khí tượng trả về). | [[owm-one-call-api-4-0#Phân trang và giới hạn bản ghi]] |
| s6 | Example of API response › How to make an API call | L92-93 | (trống) | Heading trống "How to make an API call", không có nội dung riêng. | [[owm-one-call-api-4-0#Current weather]] |
| s7 | API call | L94-107 | code:text, table | URL gọi endpoint current và bảng tham số `lat` (-90; 90), `lon` (-180; 180), `appid` bắt buộc; `units`, `lang` tuỳ chọn. | [[owm-one-call-api-4-0#Current weather]] |
| s8 | API call › Example of API call | L108-111 | prose | Lưu ý bản 4.0 chỉ có trong subscription "One Call API". | [[owm-one-call-api-4-0#Current weather]] |
| s9 | Example of API call | L112-117 | code:text | Ví dụ gọi current (Warsaw). | [[owm-one-call-api-4-0#Current weather]] |
| s10 | Example of API response | L118-158 | code:text | Ví dụ JSON current: `dt`, `sunrise`, `sunset`, `temp`, `feels_like`, `pressure`, `humidity`, `dew_point`, `uvi`, `clouds`, `visibility`, `wind_speed`, `wind_deg`, `weather`, `alerts`. | [[owm-one-call-api-4-0#Current weather]] |
| s11 | Example of API response › Fields in API response | L159-196 | prose, list | Field vắng mặt nghĩa là hiện tượng không xảy ra; current trả 1 bản ghi; danh sách field kèm đơn vị (kelvin/Celsius/Fahrenheit, hPa, %, m/s, mm/h), `visibility` tối đa 10 km, `data.alerts` là mảng ID cảnh báo; mở đầu timeline 1 phút. | [[owm-one-call-api-4-0#Current weather]] |
| s12 | Example of API response › How to make an API call | L197-198 | (trống) | Heading trống "How to make an API call", không có nội dung riêng. | [[owm-one-call-api-4-0#Timeline 1 phút]] |
| s13 | API call | L199-212 | code:text, table | URL gọi timeline phút và bảng tham số `lat`, `lon`, `appid`, `units`, `lang` giống current. | [[owm-one-call-api-4-0#Timeline 1 phút]] |
| s14 | API call › Example of API call | L213-214 | (trống) | Heading trống "Example of API call", không có nội dung riêng. | [[owm-one-call-api-4-0#Timeline 1 phút]] |
| s15 | Example of API call | L215-220 | code:text | Ví dụ gọi timeline (London). | [[owm-one-call-api-4-0#Timeline 1 phút]] |
| s16 | Example of API response | L221-245 | code:text, prose | Ví dụ JSON với `dt`, `precipitation`, `alerts`; timeline 1 phút trả tối đa 60 bản ghi. | [[owm-one-call-api-4-0#Timeline 1 phút]] |
| s17 | Example of API response › Fields in API response | L246-259 | list, prose | Field: `lat`, `lon`, `timezone`, `timezone_offset`, `data.dt`, `data.precipitation` (mm/h), `data.alerts`; mở đầu timeline 15 phút. | [[owm-one-call-api-4-0#Timeline 1 phút]] |
| s18 | Example of API response › How to make an API call | L260-261 | (trống) | Heading trống "How to make an API call", không có nội dung riêng. | [[owm-one-call-api-4-0#Timeline 15 phút]] |
| s19 | API call | L262-275 | code:text, table | URL gọi timeline và bảng tham số `lat`, `lon`, `appid`, `units`, `lang` giống current. | [[owm-one-call-api-4-0#Timeline 15 phút]] |
| s20 | API call › Example of API call | L276-277 | (trống) | Heading trống "Example of API call", không có nội dung riêng. | [[owm-one-call-api-4-0#Timeline 15 phút]] |
| s21 | Example of API call | L278-283 | code:text | Ví dụ gọi timeline (London). | [[owm-one-call-api-4-0#Timeline 15 phút]] |
| s22 | Example of API response | L284-327 | code:text, prose | Ví dụ JSON 15 phút (có `pop`, `weather`, `alerts`, `next`); trả tối đa 50 bản ghi, không có `next` nghĩa là đã lấy hết dữ liệu. | [[owm-one-call-api-4-0#Timeline 15 phút]] |
| s23 | Example of API response › Fields in API response | L328-368 | list, prose | Danh sách field timeline (nhiệt độ, áp suất, độ ẩm, mây, UV, tầm nhìn, gió, mưa/tuyết 1h, `weather`, `alerts`) và `prev`/`next`; mở đầu timeline 1 giờ. | [[owm-one-call-api-4-0#Timeline 15 phút]] |
| s24 | Example of API response › How to make an API call | L369-370 | (trống) | Heading trống "How to make an API call", không có nội dung riêng. | [[owm-one-call-api-4-0#Timeline 1 giờ]] |
| s25 | API call | L371-384 | code:text, table | URL gọi timeline và bảng tham số `lat`, `lon`, `appid`, `units`, `lang` giống current. | [[owm-one-call-api-4-0#Timeline 1 giờ]] |
| s26 | API call › Example of API call | L385-386 | (trống) | Heading trống "Example of API call", không có nội dung riêng. | [[owm-one-call-api-4-0#Timeline 1 giờ]] |
| s27 | Example of API call | L387-392 | code:text | Ví dụ gọi timeline (London). | [[owm-one-call-api-4-0#Timeline 1 giờ]] |
| s28 | Example of API response | L393-400 | code:text, prose | Khối ví dụ phản hồi chỉ là chữ giữ chỗ (bản clip không có JSON); timeline 1 giờ trả tối đa 20 bản ghi, dùng `next`/`prev`. | [[owm-one-call-api-4-0#Timeline 1 giờ]] |
| s29 | Example of API response › Fields in API response | L401-437 | list, prose | Danh sách field 1 giờ, thêm `data.pop` (xác suất mưa 0–1), và `prev`/`next`; mở đầu timeline 1 ngày. | [[owm-one-call-api-4-0#Timeline 1 giờ]] |
| s30 | Example of API response › How to make an API call | L438-439 | (trống) | Heading trống "How to make an API call", không có nội dung riêng. | [[owm-one-call-api-4-0#Timeline 1 ngày]] |
| s31 | API call | L440-453 | code:text, table | URL gọi timeline và bảng tham số `lat`, `lon`, `appid`, `units`, `lang` giống current. | [[owm-one-call-api-4-0#Timeline 1 ngày]] |
| s32 | API call › Example of API call | L454-455 | (trống) | Heading trống "Example of API call", không có nội dung riêng. | [[owm-one-call-api-4-0#Timeline 1 ngày]] |
| s33 | Example of API call | L456-461 | code:text | Ví dụ gọi timeline (London). | [[owm-one-call-api-4-0#Timeline 1 ngày]] |
| s34 | Example of API response | L462-518 | code:text, prose | Ví dụ JSON 1 ngày: `moonrise`, `moonset`, `moon_phase`, `temp` dạng object (`day`, `min`, `max`, `night`, `eve`, `morn`), `feels_like` object, `wind_gust`, `pop`, `uvi`, `prev`/`next`; trả tối đa 10 bản ghi. | [[owm-one-call-api-4-0#Timeline 1 ngày]] |
| s35 | Example of API response › Fields in API response | L519-557 | list, prose | Danh sách field 1 ngày (giống 1 giờ, có `data.pop`) và `prev`/`next`; mở đầu endpoint Weather Alert detailed information (nguồn, tên sự kiện, thời gian hiệu lực, mô tả). | [[owm-one-call-api-4-0#Timeline 1 ngày]] |
| s36 | Example of API response › How to make an API call | L558-559 | (trống) | Heading trống "How to make an API call", không có nội dung riêng. | [[owm-one-call-api-4-0#Chi tiết cảnh báo thời tiết]] |
| s37 | API call | L560-570 | code:text, table | URL gọi endpoint alert theo ID và bảng tham số `alert_id`, `appid` (đều bắt buộc). | [[owm-one-call-api-4-0#Chi tiết cảnh báo thời tiết]] |
| s38 | API call › Example of API call | L571-572 | (trống) | Heading trống "Example of API call", không có nội dung riêng. | [[owm-one-call-api-4-0#Chi tiết cảnh báo thời tiết]] |
| s39 | Example of API call | L573-578 | code:text | Ví dụ gọi alert theo ID. | [[owm-one-call-api-4-0#Chi tiết cảnh báo thời tiết]] |
| s40 | Example of API response | L579-603 | code:text | Ví dụ JSON cảnh báo của METEO-FRANCE: `id`, `sender_name`, `event`, `start`, `end`, `description` theo ngôn ngữ (fr-FR, en-GB), `tags` ["Thunderstorm"]. | [[owm-one-call-api-4-0#Chi tiết cảnh báo thời tiết]] |
| s41 | Example of API response › Fields in the API response | L604-623 | prose | Endpoint alert trả 1 bản ghi; 7 field `id`, `sender_name`, `event`, `start`, `end`, `description`, `tags`; mở đầu phần Other features. | [[owm-one-call-api-4-0#Chi tiết cảnh báo thời tiết]] |
| s42 | Example of API response › List of weather condition codes | L624-627 | prose | Link tới danh sách mã điều kiện thời tiết kèm icon (thunderstorm, drizzle, rain, snow, clouds, atmosphere...). | [[owm-one-call-api-4-0#Mã điều kiện thời tiết]] |
| s43 | Example of API response › Units of measurement | L628-633 | prose | Có 3 hệ đơn vị `standard`, `metric`, `imperial`; link danh sách tham số theo đơn vị. | [[owm-one-call-api-4-0#Đơn vị đo]] |
| s44 | API call | L634-651 | code:text, table, prose, list | URL current với `units`, bảng tham số `units` (mặc định `standard`); nhiệt độ F/C/K, gió mph và m/s; quy tắc chọn `imperial`, `metric`, mặc định Kelvin + m/s. | [[owm-one-call-api-4-0#Đơn vị đo]] |
| s45 | API call › Examples of API calls | L652-653 | (trống) | Heading không có nội dung riêng; mở 3 ví dụ đơn vị. | [[owm-one-call-api-4-0#Đơn vị đo]] |
| s46 | Standard (default) | L654-659 | code:text | Ví dụ gọi current không có units. | [[owm-one-call-api-4-0#Đơn vị đo]] |
| s47 | Metric | L660-665 | code:text | Ví dụ gọi current với metric. | [[owm-one-call-api-4-0#Đơn vị đo]] |
| s48 | Imperial | L666-671 | code:text | Ví dụ gọi current với imperial. | [[owm-one-call-api-4-0#Đơn vị đo]] |
| s49 | Imperial › Multilingual support | L672-677 | prose | Tham số `lang` dịch nội dung field `description`. | [[owm-one-call-api-4-0#Hỗ trợ đa ngôn ngữ]] |
| s50 | API call | L678-687 | code:text, table | URL current với `lang` và bảng tham số `lang` (tuỳ chọn). | [[owm-one-call-api-4-0#Hỗ trợ đa ngôn ngữ]] |
| s51 | API call › Example of API call | L688-747 | prose, code:text, list | Lưu ý subscription; ví dụ gọi current với `lang`; danh sách mã ngôn ngữ hỗ trợ (có `vi` Vietnamese, `sp, es`, `sv, se`, `ua, uk`). | [[owm-one-call-api-4-0#Hỗ trợ đa ngôn ngữ]] |
| s52 | API call › List of national weather alerts sources | L748-862 | table, prose | Bảng quốc gia → cơ quan cung cấp cảnh báo thời tiết (Albania tới Zimbabwe, gồm UK Met Office, NOAA...); lưu ý một số cơ quan có thể ngừng cung cấp. | [[owm-one-call-api-4-0#Nguồn cảnh báo thời tiết quốc gia]] |
| s53 | API call › Callback function for JavaScript code | L863-866 | prose | Truyền tên hàm `callback` cho JSONP khi dùng JavaScript. | [[owm-one-call-api-4-0#Callback cho JavaScript]] |
| s54 | API call example | L867-874 | code:text, prose | Khối ví dụ chỉ là chữ giữ chỗ (bản clip không có nội dung); mở đầu phần API errors. | [[owm-one-call-api-4-0#Callback cho JavaScript]] |
| s55 | API call example › Structure of API errors | L875-878 | prose | Gọi sai trả về payload lỗi cùng một cấu trúc cho mọi loại lỗi. | [[owm-one-call-api-4-0#Lỗi API]] |
| s56 | Example of error response | L879-890 | code:text | Ví dụ lỗi `cod` 400, `message` "Invalid date format", `parameters` ["date"]. | [[owm-one-call-api-4-0#Lỗi API]] |
| s57 | Example of error response › Errors list | L891-898 | prose, image | Câu dẫn "more detailed information about some common errors" nhưng không có danh sách lỗi, chỉ còn icon và banner cookies. | [[owm-one-call-api-4-0#Lỗi API]] |
