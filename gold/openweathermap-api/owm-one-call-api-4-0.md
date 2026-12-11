---
topic: openweathermap-api
sources: [one-call-api-4-0#s0-s57]
updated: 2026-12-07
---

# One Call API 4.0 (OpenWeather)

One Call API, endpoint version 4.0, là API thời tiết của OpenWeather trả dữ liệu theo toạ độ (lat/lon) qua 6 endpoint: thời tiết hiện tại, các timeline 1 phút / 15 phút / 1 giờ / 1 ngày và chi tiết cảnh báo thời tiết. Dữ liệu cập nhật mỗi 10 phút, gói "One Call API" cho 1.000 call/ngày miễn phí. Các endpoint timeline trả số bản ghi giới hạn mỗi lần và phân trang bằng URL `next` / `prev`.

## Tổng quan sản phẩm   ^[one-call-api-4-0#s0] ^[one-call-api-4-0#s1]

- One Call API là API "weather intelligence" hợp nhất cho developer, sản phẩm số và doanh nghiệp: thời tiết hiện tại, dự báo ngắn hạn, dự báo theo ngày dài hạn, dữ liệu lịch sử và cảnh báo thời tiết chính thức, qua một tích hợp duy nhất. Thay vì ghép nhiều endpoint, người dùng gọi theo latitude/longitude bất kỳ, nhận phản hồi có cấu trúc thống nhất.
- Bản 4.0 có **6 endpoint**. (Danh sách 6 endpoint ngay sau câu này trong trang gốc không có trong bản clip; các mục bên dưới là 6 endpoint trang mô tả: current, timeline 1min, 15min, 1h, 1day, alert.)
- Dựa trên mô hình độc quyền **OWHL™ OpenWeather Hyper-Local Forecasting Model**, **cập nhật mỗi 10 phút**. OpenWeather khuyến nghị gọi API mỗi 10 phút để có dữ liệu mới nhất.
- Bản 4.0 **chỉ có trong subscription "One Call API"**: **1.000 call/ngày miễn phí**, vượt mức thì trả theo số call. Không cần gói OpenWeather nào khác. Thêm thông tin: trang pricing, FAQ, trợ lý AI Ulla.

## Phân trang và giới hạn bản ghi   ^[one-call-api-4-0#s2] ^[one-call-api-4-0#s3] ^[one-call-api-4-0#s4] ^[one-call-api-4-0#s5]

Một số endpoint (nhất là dự báo và lịch sử) có thể trả tập dữ liệu lớn; để tăng hiệu năng, phản hồi được chia trang. Khi có phân trang, phản hồi chứa sẵn URL đầy đủ để lấy trang tiếp.

Cách hoạt động:

1. Gửi request tới endpoint.
2. Nhận phản hồi chứa dữ liệu, và nếu còn dữ liệu thì có field `next` hoặc `prev`.
3. Gọi URL trong `next` / `prev` để lấy trang sau / trước.

Ví dụ phản hồi (timeline 1 ngày):

```
{
  "lat": 51.5,
  "lon": -0.1,
  "timezone": "Europe/London",
  "timezone_offset": 3600,
  "data": [
    {
      "dt": 1777460400,
      "sunrise": 1777437375,
      "sunset": 1777490344,
      "moonrise": 1777482960,
      "moonset": 1777433400,
      "moon_phase": 0.43,
      ...
      }
    ...
  ],
  "prev": "https://api.openweathermap.org/data/4.0/onecall/timeline/1day?cnt=10&lat=51.5000&lon=-0.1000&start=1776596400&appid={API key}",
  "next": "https://api.openweathermap.org/data/4.0/onecall/timeline/1day?cnt=10&lat=51.5000&lon=-0.1000&start=1778324400&appid={API key}"
}
```

Bản 4.0 phân trang **theo timeline**, đi tới hoặc lùi theo thời gian:

| Tham số | Ý nghĩa |
| --- | --- |
| `start` | Thời điểm UTC làm mốc bắt đầu timeline. Bản ghi trước và sau mốc này lấy qua link phân trang. Không truyền `start` thì mặc định là giờ UTC hiện tại. |
| `next` | URL lấy phần bản ghi kế tiếp (tiến về sau trên timeline). |
| `prev` | URL lấy phần bản ghi trước đó (lùi về trước trên timeline). |

Giới hạn bản ghi:

- Mỗi endpoint trả tối đa một số bản ghi cố định mỗi phản hồi (ghi ở từng endpoint bên dưới: current 1, 1min 60, 15min 50, 1h 20, 1day 10, alert 1).
- Nếu dữ liệu vượt giới hạn, phản hồi có `next` và/hoặc `prev` để lấy tiếp.
- **Mỗi request phân trang qua `next` / `prev` tính là một API call riêng** theo gói subscription.

## Tham số chung của các endpoint thời tiết   ^[one-call-api-4-0#s7]

Endpoint current và bốn endpoint timeline (1min, 15min, 1h, 1day) dùng cùng một bảng tham số:

| Tham số | Bắt buộc | Mô tả |
| --- | --- | --- |
| `lat` | required | Latitude, decimal (-90; 90). Đổi tên thành phố / ZIP sang toạ độ (hoặc ngược lại) bằng Geocoding API. |
| `lon` | required | Longitude, decimal (-180; 180). Đổi tên thành phố / ZIP sang toạ độ (hoặc ngược lại) bằng Geocoding API. |
| `appid` | required | API key riêng (xem ở trang tài khoản, tab "API key"). |
| `units` | optional | Đơn vị đo: `standard`, `metric`, `imperial`. Không truyền thì dùng `standard`. Xem [[#Đơn vị đo]]. |
| `lang` | optional | Ngôn ngữ của output. Xem [[#Hỗ trợ đa ngôn ngữ]]. |

## Current weather   ^[one-call-api-4-0#s5] ^[one-call-api-4-0#s6] ^[one-call-api-4-0#s7] ^[one-call-api-4-0#s8] ^[one-call-api-4-0#s9] ^[one-call-api-4-0#s10] ^[one-call-api-4-0#s11]

Trả điều kiện thời tiết hiện tại tại một vị trí: nhiệt độ, nhiệt độ cảm nhận, áp suất, độ ẩm, điểm sương, chỉ số UV, mây, tầm nhìn, tốc độ và hướng gió, giờ mặt trời mọc/lặn, mô tả điều kiện kèm icon. Dùng cho ứng dụng cần "ảnh chụp" thời tiết tức thời.

```
https://api.openweathermap.org/data/4.0/onecall/current?lat={lat}&lon={lon}&appid={API key}
```

Tham số: bảng ở [[#Tham số chung của các endpoint thời tiết]]. Lưu ý: bản 4.0 **chỉ** có trong subscription "One Call API".

Ví dụ gọi:

```
https://api.openweathermap.org/data/4.0/onecall/current?lat=52.2297&lon=21.0122&units=metric&lang=en&appid={API key}
```

Ví dụ phản hồi:

```
{
  "lat": 51.5,
  "lon": -0.1,
  "timezone": "Europe/London",
  "timezone_offset": 3600,
  "data": [
    {
      "dt": 1777449371,
      "sunrise": 1777437375,
      "sunset": 1777490344,
      "temp": 286.42,
      "feels_like": 285.32,
      "pressure": 1024,
      "humidity": 58,
      "dew_point": 278.34,
      "uvi": 1.55,
      "clouds": 0,
      "visibility": 10000,
      "wind_speed": 8.23,
      "wind_deg": 70,
      "weather": [
        {
          "id": 800,
          "main": "Clear",
          "description": "sky is clear",
          "icon": "01d"
        }
      ]
      "alerts": [
        "8B46C632-DCA7-44D7-8BDF-02445621BAFF",
        "29F58A35-BB91-4A73-9F46-9FC64BDF604F",
        ...
    ]
    }
  ]
}
```

Field không xuất hiện trong phản hồi nghĩa là hiện tượng đó không xảy ra lúc đo tại vị trí; chỉ dữ liệu đo hoặc tính được mới được trả. **Endpoint current trả 1 bản ghi.**

| Field | Mô tả |
| --- | --- |
| `lat` | Latitude của vị trí, decimal (−90; 90) |
| `lon` | Longitude của vị trí, decimal (-180; 180) |
| `timezone` | Tên timezone của vị trí |
| `timezone_offset` | Độ lệch so với UTC, tính bằng giây |
| `data.dt` | Thời điểm hiện tại, Unix, UTC |
| `data.sunrise` | Giờ mặt trời mọc, Unix, UTC. Vùng cực trong thời kỳ mặt trời nửa đêm / đêm địa cực không trả field này |
| `data.sunset` | Giờ mặt trời lặn, Unix, UTC. Vùng cực trong thời kỳ mặt trời nửa đêm / đêm địa cực không trả field này |
| `data.temp` | Nhiệt độ. Mặc định kelvin, metric: Celsius, imperial: Fahrenheit |
| `data.feels_like` | Nhiệt độ theo cảm nhận của con người. Mặc định kelvin, metric: Celsius, imperial: Fahrenheit |
| `data.pressure` | Áp suất khí quyển ở mực nước biển, hPa |
| `data.humidity` | Độ ẩm, % |
| `data.dew_point` | Nhiệt độ (thay đổi theo áp suất và độ ẩm) mà dưới nó hơi nước bắt đầu ngưng tụ, tạo sương. Mặc định kelvin, metric: Celsius, imperial: Fahrenheit |
| `data.clouds` | Độ phủ mây, % |
| `data.uvi` | Chỉ số UV hiện tại |
| `data.visibility` | Tầm nhìn trung bình, mét. Tối đa 10 km |
| `data.wind_speed` | Tốc độ gió. Mặc định m/s, metric: m/s, imperial: miles/hour |
| `data.wind_gust` | (nếu có) Gió giật. Mặc định m/s, metric: m/s, imperial: miles/hour |
| `data.wind_deg` | Hướng gió, độ (khí tượng) |
| `data.rain.1h` | (nếu có) Lượng mưa, mm/h. Chỉ có đơn vị mm/h |
| `data.snow.1h` | (nếu có) Lượng tuyết, mm/h. Chỉ có đơn vị mm/h |
| `data.weather.id` | Weather condition id (xem [[#Mã điều kiện thời tiết]]) |
| `data.weather.main` | Nhóm tham số thời tiết (Rain, Snow...) |
| `data.weather.description` | Điều kiện thời tiết trong nhóm; dịch được theo `lang` |
| `data.weather.icon` | Weather icon id |
| `data.alerts` | Mảng ID cảnh báo thời tiết cho vị trí và thời điểm. Mỗi ID dùng để lấy chi tiết qua [[#Chi tiết cảnh báo thời tiết]]. Cảnh báo quốc gia mặc định bằng tiếng Anh; một số cơ quan chỉ cung cấp mô tả bằng ngôn ngữ địa phương |

## Timeline 1 phút   ^[one-call-api-4-0#s11] ^[one-call-api-4-0#s12] ^[one-call-api-4-0#s13] ^[one-call-api-4-0#s14] ^[one-call-api-4-0#s15] ^[one-call-api-4-0#s16] ^[one-call-api-4-0#s17]

```
https://api.openweathermap.org/data/4.0/onecall/timeline/1min?lat={lat}&lon={lon}&appid={API key}
```

Tham số: bảng ở [[#Tham số chung của các endpoint thời tiết]].

Ví dụ gọi:

```
https://api.openweathermap.org/data/4.0/onecall/timeline/1min?lat=51.5&lon=-0.1&appid={API key}
```

Ví dụ phản hồi:

```
{
  "lat": 51.5,
  "lon": -0.1,
  "timezone": "Europe/London",
  "timezone_offset": 3600,
  "data": [
    {
      "dt": 1777451940,
      "precipitation": 0,
      "alerts": [
        "8B46C632-DCA7-44D7-8BDF-02445621BAFF",
        "29F58A35-BB91-4A73-9F46-9FC64BDF604F",
        ...
    ],
...
  ]
  
}
```

**Timeline 1 phút trả tối đa 60 bản ghi.**

Field: `lat`, `lon`, `timezone`, `timezone_offset` (như current), và trong `data`:

- `data.dt` — thời điểm của dữ liệu dự báo, Unix, UTC
- `data.precipitation` — lượng mưa, mm/h (chỉ có đơn vị mm/h)
- `data.alerts` — mảng ID cảnh báo (như current)

## Timeline 15 phút   ^[one-call-api-4-0#s17] ^[one-call-api-4-0#s18] ^[one-call-api-4-0#s19] ^[one-call-api-4-0#s20] ^[one-call-api-4-0#s21] ^[one-call-api-4-0#s22] ^[one-call-api-4-0#s23]

```
https://api.openweathermap.org/data/4.0/onecall/timeline/15min?lat={lat}&lon={lon}&appid={API key}
```

Tham số: bảng ở [[#Tham số chung của các endpoint thời tiết]].

Ví dụ gọi:

```
https://api.openweathermap.org/data/4.0/onecall/timeline/15min?lat=51.5&lon=-0.1&appid={API key}
```

Ví dụ phản hồi:

```
{
  "lat": 51.5,
  "lon": -0.1,
  "timezone": "Europe/London",
  "timezone_offset": 3600,
  "data": [
    {
      "dt": 1777452300,
      "temp": 287.95,
      "feels_like": 286.75,
      "pressure": 1024,
      "humidity": 48,
      "dew_point": 277.2,
      "uvi": 2.36,
      "clouds": 0,
      "visibility": 10000,
      "wind_speed": 7.41,
      "wind_deg": 70,
      "pop": 0,
      "weather": [
        {
          "id": 800,
          "main": "Clear",
          "description": "sky is clear",
          "icon": "01d"
        }
      ],
      "alerts": [
        "8B46C632-DCA7-44D7-8BDF-02445621BAFF",
        "29F58A35-BB91-4A73-9F46-9FC64BDF604F",
        ...
    ]
    },
    ...
  ],
"next": "https://api.openweathermap.org/data/4.0/onecall/timeline/15min?lat=51.5000&lon=-0.1000&start=1777497300&appid={API key}"
}
```

**Timeline 15 phút trả tối đa 50 bản ghi mỗi phản hồi.** Muốn lấy đủ dữ liệu, xem field `next`: nếu có, đó là URL sẵn để lấy phần tiếp; nếu không có `next` thì đã lấy hết dữ liệu (xem [[#Phân trang và giới hạn bản ghi]]).

Field: `lat`, `lon`, `timezone`, `timezone_offset`, và trong `data` cùng nghĩa, cùng đơn vị như bảng field của [[#Current weather]]: `data.dt` (thời điểm dữ liệu dự báo, Unix, UTC), `data.temp`, `data.feels_like`, `data.pressure` (hPa, mực nước biển), `data.humidity`, `data.dew_point`, `data.clouds`, `data.uvi`, `data.visibility` (tối đa 10 km), `data.wind_speed`, `data.wind_gust` (nếu có), `data.wind_deg`, `data.rain.1h` / `data.snow.1h` (nếu có, mm/h), `data.weather.id` / `.main` / `.description` / `.icon`, `data.alerts`. Thêm hai field cấp gốc:

- `prev` — URL do API sinh để lấy phần dữ liệu trước khoảng thời gian hiện tại, cùng tham số truy vấn.
- `next` — URL do API sinh để lấy phần dữ liệu sau khoảng thời gian hiện tại, cùng tham số truy vấn.

Ví dụ phản hồi có `pop`, nhưng danh sách field của mục này trong trang gốc không mô tả `pop` (mô tả `pop` có ở [[#Timeline 1 giờ]]).

## Timeline 1 giờ   ^[one-call-api-4-0#s23] ^[one-call-api-4-0#s24] ^[one-call-api-4-0#s25] ^[one-call-api-4-0#s26] ^[one-call-api-4-0#s27] ^[one-call-api-4-0#s28] ^[one-call-api-4-0#s29]

```
https://api.openweathermap.org/data/4.0/onecall/timeline/1h?lat={lat}&lon={lon}&appid={API key}
```

Tham số: bảng ở [[#Tham số chung của các endpoint thời tiết]].

Ví dụ gọi:

```
https://api.openweathermap.org/data/4.0/onecall/timeline/1h?lat=51.5&lon=-0.1&appid={API key}
```

Ví dụ phản hồi: bản clip chỉ có dòng giữ chỗ, không có JSON:

```
To view the API response, expand the example by clicking the triangle.
```

**Timeline 1 giờ trả tối đa 20 bản ghi mỗi phản hồi.** Dùng `next` và `prev` (URL sẵn) để lấy phần sau / trước; không có `next` hoặc `prev` nghĩa là hướng đó không còn bản ghi.

Field: giống [[#Timeline 15 phút]] (`lat`, `lon`, `timezone`, `timezone_offset`, `data.dt`, `data.temp`, `data.feels_like`, `data.pressure`, `data.humidity`, `data.dew_point`, `data.uvi`, `data.clouds`, `data.visibility`, `data.wind_speed`, `data.wind_gust`, `data.wind_deg`, `data.rain.1h`, `data.snow.1h`, `data.weather`, `data.alerts`, `prev`, `next`), thêm:

- `data.pop` — xác suất có mưa, giá trị từ 0 đến 1 (0 = 0%, 1 = 100%).

## Timeline 1 ngày   ^[one-call-api-4-0#s29] ^[one-call-api-4-0#s30] ^[one-call-api-4-0#s31] ^[one-call-api-4-0#s32] ^[one-call-api-4-0#s33] ^[one-call-api-4-0#s34] ^[one-call-api-4-0#s35]

```
https://api.openweathermap.org/data/4.0/onecall/timeline/1day?lat={lat}&lon={lon}&appid={API key}
```

Tham số: bảng ở [[#Tham số chung của các endpoint thời tiết]].

Ví dụ gọi:

```
https://api.openweathermap.org/data/4.0/onecall/timeline/1day?lat=51.5&lon=-0.1&appid={API key}
```

Ví dụ phản hồi:

```
{
  "lat": 51.5,
  "lon": -0.1,
  "timezone": "Europe/London",
  "timezone_offset": 3600,
  "data": [
    {
      "dt": 1777460400,
      "sunrise": 1777437375,
      "sunset": 1777490344,
      "moonrise": 1777482960,
      "moonset": 1777433400,
      "moon_phase": 0.43,
      "temp": {
        "day": 288.16,
        "min": 280.7,
        "max": 290.05,
        "night": 285.7,
        "eve": 289.38,
        "morn": 282.78
      },
      "feels_like": {
        "day": 286.89,
        "night": 284.58,
        "eve": 288.31,
        "morn": 279.89
      },
      "pressure": 1024,
      "humidity": 45,
      "dew_point": 276.33,
      "wind_speed": 8.35,
      "wind_deg": 76,
      "wind_gust": 15.34,
      "weather": [
        {
          "id": 800,
          "main": "Clear",
          "description": "sky is clear",
          "icon": "01d"
        }
      ],
      "clouds": 0,
      "pop": 0,
      "uvi": 4.82
    },
    ...
  ],
  "prev": "https://api.openweathermap.org/data/4.0/onecall/timeline/1day?cnt=10&lat=51.5000&lon=-0.1000&start=1776596400&appid={API key}",
  "next": "https://api.openweathermap.org/data/4.0/onecall/timeline/1day?cnt=10&lat=51.5000&lon=-0.1000&start=1778324400&appid={API key}"
}
```

**Timeline 1 ngày trả tối đa 10 bản ghi mỗi phản hồi.** Dùng `next` và `prev` để lấy phần sau / trước; không có `next` hoặc `prev` nghĩa là hướng đó không còn bản ghi.

Field: danh sách giống hệt [[#Timeline 1 giờ]] (kể cả `data.pop`). Ví dụ phản hồi còn có `sunrise`, `sunset`, `moonrise`, `moonset`, `moon_phase`, và `temp` / `feels_like` dạng object theo buổi (`day`, `min`, `max`, `night`, `eve`, `morn`); danh sách field của mục này trong trang gốc không mô tả các field đó.

## Chi tiết cảnh báo thời tiết   ^[one-call-api-4-0#s35] ^[one-call-api-4-0#s36] ^[one-call-api-4-0#s37] ^[one-call-api-4-0#s38] ^[one-call-api-4-0#s39] ^[one-call-api-4-0#s40] ^[one-call-api-4-0#s41]

Endpoint **Weather Alert detailed information** trả đầy đủ thông tin một cảnh báo theo ID (ID lấy từ `data.alerts` của các endpoint trên): nguồn cảnh báo, tên sự kiện, thời gian hiệu lực, mô tả chi tiết hiểm hoạ và tác động có thể xảy ra.

```
https://api.openweathermap.org/data/4.0/onecall/alert/{alert_id}?appid=KEY
```

| Tham số | Bắt buộc | Mô tả |
| --- | --- | --- |
| `alert_id` | required | Alert ID |
| `appid` | required | API key riêng (trang tài khoản, tab "API key") |

Ví dụ gọi:

```
https://api.openweathermap.org/data/4.0/onecall/alert/8B46C632-DCA7-44D7-8BDF-02445621BAFF?appid={API key}
```

Ví dụ phản hồi:

```
{
  "id": "2.49.0.0.250.0.FR.20260827100603.644023:FR615:a512b287066f8f19b5b02accccec835d",
  "sender_name": "METEO-FRANCE",
  "event": "",
  "start": 1787817940,
  "end": 1787868000,
  "description": [
    {
      "language": "fr-FR",
      "description": "Des phénomènes habituels dans la région mais occasionnellement et localement dangereux sont prévus (exemple : mistral, orage d'été, montée des eaux, fortes vagues submergeant le littoral)."
    },
    {
      "language": "en-GB",
      "description": "Moderate damages may occur, especially in vulnerable or in exposed areas and to people who carry out weather-related activities."
    }
  ],
  "tags": [
    "Thunderstorm"
  ]
}
```

**Endpoint alert trả 1 bản ghi.**

| Field | Mô tả |
| --- | --- |
| `id` | Alert ID |
| `sender_name` | Tên nguồn cảnh báo (xem [[#Nguồn cảnh báo thời tiết quốc gia]]) |
| `event` | Tên sự kiện cảnh báo |
| `start` | Thời điểm bắt đầu cảnh báo, Unix, UTC |
| `end` | Thời điểm kết thúc cảnh báo, Unix, UTC |
| `description` | Mô tả cảnh báo |
| `tags` | Loại thời tiết nguy hiểm |

## Mã điều kiện thời tiết   ^[one-call-api-4-0#s42]

Trang gốc dẫn link tới danh sách weather condition codes kèm icon (thunderstorm, drizzle, rain, snow, clouds, atmosphere...). Bản clip không có bảng mã.

## Đơn vị đo   ^[one-call-api-4-0#s43] ^[one-call-api-4-0#s44] ^[one-call-api-4-0#s45] ^[one-call-api-4-0#s46] ^[one-call-api-4-0#s47] ^[one-call-api-4-0#s48]

Có 3 hệ đơn vị: `standard`, `metric`, `imperial` (trang gốc có link danh sách mọi tham số API kèm đơn vị).

```
https://api.openweathermap.org/data/4.0/onecall/current?lat={lat}&lon={lon}&units={units}&appid={API key}
```

| Tham số | Bắt buộc | Mô tả |
| --- | --- | --- |
| `units` | optional | `standard`, `metric`, `imperial`. Không truyền thì dùng `standard`. |

- Nhiệt độ có Fahrenheit, Celsius, Kelvin; tốc độ gió có miles/hour và meter/sec.
- Fahrenheit + miles/hour: `units=imperial`.
- Celsius + meter/sec: `units=metric`.
- Kelvin + meter/sec là mặc định, không cần truyền `units`.

Ví dụ:

```
# Standard (default)
https://api.openweathermap.org/data/4.0/onecall/current?lat=30.489772&lon=-99.771335&appid={API key}

# Metric
https://api.openweathermap.org/data/4.0/onecall/current?lat=30.489772&lon=-99.771335&units=metric&appid={API key}

# Imperial
https://api.openweathermap.org/data/4.0/onecall/current?lat=30.489772&lon=-99.771335&units=imperial&appid={API key}
```

## Hỗ trợ đa ngôn ngữ   ^[one-call-api-4-0#s49] ^[one-call-api-4-0#s50] ^[one-call-api-4-0#s51]

Tham số `lang` (optional) cho output theo ngôn ngữ chọn; nội dung field `description` được dịch.

```
https://api.openweathermap.org/data/4.0/onecall/current?lat={lat}&lon={lon}&lang={lang}&appid={API key}
```

Ví dụ (lưu ý bản 4.0 chỉ có trong subscription "One Call API"):

```
https://api.openweathermap.org/data/4.0/onecall/current?lat=30.489772&lon=-99.771335&lang=zh_cn&appid={API key}
```

Mã ngôn ngữ hỗ trợ:

| Mã | Ngôn ngữ | Mã | Ngôn ngữ |
| --- | --- | --- | --- |
| `sq` | Albanian | `kr` | Korean |
| `af` | Afrikaans | `ku` | Kurmanji (Kurdish) |
| `ar` | Arabic | `la` | Latvian |
| `az` | Azerbaijani | `lt` | Lithuanian |
| `eu` | Basque | `mk` | Macedonian |
| `be` | Belarusian | `no` | Norwegian |
| `bg` | Bulgarian | `fa` | Persian (Farsi) |
| `ca` | Catalan | `pl` | Polish |
| `zh_cn` | Chinese Simplified | `pt` | Portuguese |
| `zh_tw` | Chinese Traditional | `pt_br` | Português Brasil |
| `hr` | Croatian | `ro` | Romanian |
| `cz` | Czech | `ru` | Russian |
| `da` | Danish | `sr` | Serbian |
| `nl` | Dutch | `sk` | Slovak |
| `en` | English | `sl` | Slovenian |
| `fi` | Finnish | `sp, es` | Spanish |
| `fr` | French | `sv, se` | Swedish |
| `gl` | Galician | `th` | Thai |
| `de` | German | `tr` | Turkish |
| `el` | Greek | `ua, uk` | Ukrainian |
| `he` | Hebrew | `vi` | Vietnamese |
| `hi` | Hindi | `zu` | Zulu |
| `hu` | Hungarian | | |
| `is` | Icelandic | | |
| `id` | Indonesian | | |
| `it` | Italian | | |
| `ja` | Japanese | | |

## Nguồn cảnh báo thời tiết quốc gia   ^[one-call-api-4-0#s52]

| Country | Agency |
| --- | --- |
| Albania | Institute of GeoSciences, Energy, Water and Environment of Albania |
| Algeria | National Meteorological Office |
| Argentina | National Weather Service of Argentina |
| Australia | Australian Bureau of Meteorology |
| Austria | Central Institute for Meteorology and Geodynamics; Water Balance Department |
| Bahrain | Bahrain Meteorological Directorate |
| Barbados | Barbados Meteorological Service |
| Belarus | State institution "Republican center for hydrometeorology, control of radioactive contamination and environmental monitoring" (Belhydromet) |
| Belgium | Royal Meteorological Institute |
| Belize | National Meteorological Service of Belize |
| Benin | National Meteorological Agency (METEO-BENIN) |
| Bosnia and Herzegovina | Federal Hydrometeorological Institute of BiH; Republic Hydrometeorological Institute |
| Botswana | Botswana Meteorological Services |
| Brazil | National Meteorological Institute - INMET |
| Bulgaria | National Institute of Meteorology and Hydrology - Plovdiv branch |
| Cameroon | Cameroon National Meteorological Service |
| Canada | Alberta Emergency Management Agency (Government of Alberta, Ministry of Municipal Affairs); Meteorological Service of Canada; Quebec Ministry of Public Safety; Yukon Emergency Measures Organization; Manitoba Emergency Management Organization |
| Chile | Meteorological Directorate of Chile |
| Congo | National Civil Aviation Agency (ANAC Congo) |
| Costa Rica | National Meteorological Institute of Costa Rica |
| Croatia | State Hydrometeorological Institute (DHMZ) |
| Curacao and Sint Maarten | Meteorological Department Curacao |
| Cyprus | Republic of Cyprus - Department of Meteorology |
| Czech Republic | Czech Hydrometeorological Institute |
| Denmark | Danish Meteorological Institute |
| Ecuador | Ecuadoran Institute for Meteorology and Hydrology (INAMHI) |
| Egypt | Egyptian Meteorological Authority |
| Estonia | Estonian Environment Agency |
| Eswatini | Eswatini Meteorological Service |
| Finland | Finnish Meteorological Institute |
| France | Meteo-France |
| Gabon | General Directorate of Meteorology of Gabon |
| Germany | German Meteorological Office |
| Ghana | Ghana Meteorological Agency |
| Greece | Hellenic National Meteorological Service |
| Guinea | National Meteorological Agency of Guinea |
| Guyana | Hydrometeorological Service of Guyana |
| Hong Kong China | Hong Kong Observatory |
| Hungary | Hungarian Meteorological Service |
| Iceland | Icelandic Meteorological Office |
| India | India Meteorological Department |
| Indonesia | Agency for Meteorology Climatology and Geophysics of Republic Indonesia (BMKG); InaTEWS BMKG |
| Ireland | Met Eireann - Irish Meteorological Service |
| Israel | Israel Meteorological Service |
| Italy | Italian Air Force National Meteorological Service |
| Ivory Coast | Airport, aeronautical and meteorological operating and development company (SODEXAM) |
| Jamaica | Meteorological Service of Jamaica |
| Japan | Japan Meteorological Business Support Center |
| Jordan | Jordanian Meteorological Department |
| Kazakhstan | National Hydrometeorological Service of the Republic of Kazakhstan (Kazhydromet) |
| Kenya | Kenya Meteorological Department |
| Kuwait | Kuwait Meteorological Department |
| Latvia | Latvian Environment, Geology and Meteorology Center |
| Lesotho | Lesotho Meteorological Services |
| Libya | Libyan National Meteorological Center |
| Lithuania | Lithuanian Hydrometeorological Service under the Ministry of Environment of the Republic of Lithuania (LHMS) |
| Luxembourg | Luxembourg Airport Administration |
| Macao China | Macao Meteorological and Geophysical Bureau |
| Madagascar | METEO Madagascar |
| Malawi | Malawi Department of Climate Change and Meteorological Services |
| Maldives | Maldives Meteorological Service |
| Mauritania | National Meteorological Office of Mauritania |
| Mauritius | Mauritius Meteorological Services |
| Mexico | CONAGUA - National Meteorological Service of Mexico |
| Moldova | State Hydrometeorological Service of Moldova |
| Mongolia | National Agency Meteorology and the Environmental Monitoring of Mongolia |
| Mozambique | National Institute of Meteorology of Mozambique |
| Myanmar | Myanmar Department of Meteorology and Hydrology |
| Netherlands | Royal Netherlands Meteorological Institute (KNMI) |
| New Zealand | Meteorological Service of New Zealand Limited; National Emergency Management Agency; Fire and Emergency New Zealand; Civil Defence Emergency Management (CDEM) Groups |
| New Zealand | New Zealand Emergency Mobile Alert |
| Niger | National Meteorological Directorate of Niger |
| Nigeria | Nigerian Meteorological Agency (NiMet) |
| North Macedonia | National Hydrometeorological Service - Republic of Macedonia |
| Norway | Norwegian Meteorological Institute; Norwegian Water Resources and Energy Directorate |
| Paraguay | Directorate of Meteorology and Hydrology |
| Philippines | Philippine Atmospheric Geophysical and Astronomical Services Administration |
| Poland | Institute of Meteorology and Water Management (IMGW-PIB) |
| Portugal | Portuguese Institute of Sea and Atmosphere, I.P. |
| Qatar | Qatar Meteorology Department |
| Republic of Korea | Korea Meteorological Administration, Weather Information |
| Romania | National Meteorological Administration |
| Russia | Hydrometcenter of Russia |
| Saudi Arabia | National Center for Meteorology - Kingdom of Saudi Arabia |
| Serbia | Republic Hydrometeorological Service of Serbia |
| Seychelles | Seychelles Meteorological Authority |
| Singapore | Meteorological Service Singapore |
| Slovakia | Slovak Hydrometeorological Institute |
| Slovenia | National Meteorological Service of Slovenia |
| Solomon Islands | Solomon Islands Meteorological Services |
| South Africa | South African Weather Service (SAWS) |
| Spain | State Meteorological Agency (AEMET) |
| Sudan | Sudan Meteorological Authority |
| Sweden | Swedish Meteorological and Hydrological Institute |
| Switzerland | MeteoSwiss |
| Tanzania | Tanzania Meteorological Authority |
| Thailand | Thai Meteorological Department |
| Timor-Leste | National Directorate of Meteorology and Geophysics of Timor-Leste |
| Trinidad and Tobago | Trinidad and Tobago Meteorological Service |
| Ukraine | Ukrainian Hydrometeorological Center |
| United Arab Emirates (UAE) | National Center of Meteorology (NCM), United Arab Emirates |
| United Kingdom of Great Britain and Northern Ireland | UK Met Office |
| Uruguay | Uruguayan Institute of Meteorology |
| USA | Environmental Protection Agency (EPA), Air Quality Alerts; Integrated Public Alert and Warning System (IPAWS); National Oceanic and Atmospheric Administration (NOAA), National Tsunami Warning Center; National Oceanic and Atmospheric Administration (NOAA), National Weather Service; National Oceanic and Atmospheric Administration (NOAA), National Weather Service - Marine Zones; U.S. Geological Survey (USGS), Volcano Hazard Program |
| Uzbekistan | Uzhydromet |
| Yemen | Yemeni Civil Aviation and Meteorology Authority (CAMA) |
| Zambia | Meteorological Department Zambia |
| Zimbabwe | Meteorological Services Department |

Một số cơ quan trong danh sách có thể ngừng cung cấp cảnh báo cho OpenWeather; không nhận được cảnh báo từ cơ quan nào thì liên hệ info@openweathermap.org. OpenWeather đang mở rộng danh sách đối tác.

## Callback cho JavaScript   ^[one-call-api-4-0#s53] ^[one-call-api-4-0#s54]

Khi dùng JavaScript, truyền tên hàm `callback` để nhận kết quả dạng JSONP. Ví dụ gọi ("API call example") trong bản clip chỉ là dòng giữ chỗ, không có URL hay phản hồi:

```
To view the API response, expand the example by clicking the triangle.
```

## Lỗi API   ^[one-call-api-4-0#s54] ^[one-call-api-4-0#s55] ^[one-call-api-4-0#s56] ^[one-call-api-4-0#s57]

Gọi API sai sẽ nhận phản hồi lỗi; mọi loại lỗi dùng chung một cấu trúc payload:

```
{
    "cod":400,
    "message":"Invalid date format",
    "parameters": [
        "date"
    ]
}
```

Trang gốc có mục "Errors list" mô tả các lỗi thường gặp, nhưng bản clip chỉ còn câu dẫn và một icon, không có danh sách lỗi.

## Liên kết
- [[#Phân trang và giới hạn bản ghi]] **DETAILS** → [[#Tổng quan sản phẩm]] — tổng quan giới thiệu phân trang, mục này nêu cách làm và giới hạn
- [[#Timeline 15 phút]] **APPLIES_RULE** → [[#Phân trang và giới hạn bản ghi]] — tối đa 50 bản ghi, lấy tiếp qua `next`
- [[#Timeline 1 giờ]] **APPLIES_RULE** → [[#Phân trang và giới hạn bản ghi]] — tối đa 20 bản ghi, lấy tiếp qua `next` / `prev`
- [[#Timeline 1 ngày]] **APPLIES_RULE** → [[#Phân trang và giới hạn bản ghi]] — tối đa 10 bản ghi, lấy tiếp qua `next` / `prev`
- [[#Current weather]] **USES** → [[#Tham số chung của các endpoint thời tiết]] — cùng bảng tham số `lat`, `lon`, `appid`, `units`, `lang`
- [[#Timeline 1 phút]] **USES** → [[#Tham số chung của các endpoint thời tiết]] — cùng bảng tham số
- [[#Timeline 15 phút]] **USES** → [[#Tham số chung của các endpoint thời tiết]] — cùng bảng tham số
- [[#Timeline 1 giờ]] **USES** → [[#Tham số chung của các endpoint thời tiết]] — cùng bảng tham số
- [[#Timeline 1 ngày]] **USES** → [[#Tham số chung của các endpoint thời tiết]] — cùng bảng tham số
- [[#Chi tiết cảnh báo thời tiết]] **CONSUMES** → [[#Current weather]] — `alert_id` lấy từ mảng `data.alerts`
- [[#Chi tiết cảnh báo thời tiết]] **DETAILS** → [[#Nguồn cảnh báo thời tiết quốc gia]] — `sender_name` là cơ quan trong danh sách nguồn
- [[#Đơn vị đo]] **DETAILS** → [[#Tham số chung của các endpoint thời tiết]] — chi tiết tham số `units`
- [[#Hỗ trợ đa ngôn ngữ]] **DETAILS** → [[#Tham số chung của các endpoint thời tiết]] — chi tiết tham số `lang`
- [[#Mã điều kiện thời tiết]] **DETAILS** → [[#Current weather]] — danh sách mã cho field `data.weather.id`

## Key Takeaways
- Một subscription "One Call API": 1.000 call/ngày miễn phí, vượt thì trả theo call; mỗi trang phân trang tính là một call.
- Dữ liệu cập nhật mỗi 10 phút; OpenWeather khuyến nghị gọi với tần suất này.
- Giới hạn bản ghi mỗi phản hồi: current 1, 1min 60, 15min 50, 1h 20, 1day 10, alert 1.
- Phân trang theo timeline: mốc `start` (mặc định giờ UTC hiện tại), lấy tiếp bằng URL `next` / `prev` có sẵn; không có `next` / `prev` là đã hết theo hướng đó.
- Mặc định đơn vị `standard` (Kelvin, m/s); `metric` cho Celsius, `imperial` cho Fahrenheit + mph.
- Bản clip thiếu: danh sách 6 endpoint ở phần tổng quan, JSON ví dụ của timeline 1 giờ, ví dụ callback và danh sách lỗi.

## Nguồn
- [[one-call-api-4-0]] (silver) — https://openweathermap.org/api/one-call-4?collection=one_call_api
