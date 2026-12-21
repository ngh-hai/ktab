# KTAB × Topstep · Đọc trước khi tiếp tục

Cập nhật ngày 20/12/2026, giờ Việt Nam. Đây là bản bàn giao độc lập. Có thể chuyển cả thư mục sang công cụ AI khác mà không cần lịch sử chat.

**Mục tiêu của chủ dự án** là bot tự động hoàn toàn trên máy Windows cá nhân cho cả Test và Master. Bot nhận ra phiên Mỹ, chọn setup, tính rủi ro, vào và thoát lệnh, tự dừng và ghi nhật ký. Người dùng muốn biết chiến lược có hiệu quả thực sự trước khi trả phí. Trao đổi bằng tiếng Việt và quy đổi thời gian sang giờ Việt Nam.

**Ưu tiên hiện tại · Ôn lý thuyết** — Tạm gác bot và nghiên cứu full size theo yêu cầu người học. Mở [sổ tay tương tác bài 13](13.KTAB_So_tay_Thuc_hanh.html) trong trình duyệt. Có 7 chủ đề, bảng tra phiên và 20 câu hỏi chia 4 lượt. [Bài 07 · Hợp lưu](13.KTAB_So_tay_Thuc_hanh.html#hop-luu) có 5 hình tình huống đổi được hướng mua và bán, phân biệt EMA 9 + Range, Cá + Pivot, ORB + Pre-market, hợp lưu thiếu volume và vùng kẹp. Nguồn từ buổi 4, 5 và 6, nhất là đoạn 08:34–10:49 trong transcript.txt. Đây là bài ôn lý thuyết, chưa kiểm định hiệu quả. Hình là ví dụ tự vẽ. Bắt đầu với EMA 9/34, tách cột Vol trắng, đường trung bình Vol và vùng giá kẹp EMA 34–VWAP hoặc Cá–VWAP. Khi ôn cú cắt dùng quy ước thận trọng của buổi 5, không nhận cú Vol trắng dù EMA có màu. Có thể hỏi từng tình huống, đợi người học trả lời trước khi giải thích.

**TradingView · 20/12/2026** — Theo yêu cầu người dùng, đã gỡ Lab 01, Audit 02, Timing 03 và Combine 04 khỏi biểu đồ MNQ1! 2 phút, lưu bố cục Vô danh và xóa bản KTAB Lab 01 | MNQ 2m trong My scripts. Đã kiểm tra các chỉ báo cũ còn nguyên, My scripts còn 9/21 EMA Cloud (Clean). Các mốc bên dưới về bản đã lưu hoặc ẩn trên biểu đồ là lịch sử. Mã Pine và kết quả nghiên cứu vẫn nằm trong thư mục dự án.

**Combine 04 · 20/12/2026** — Đã xong [bài 12 về EMA 9/34 full size](12.KTAB_EMA_934_Combine_50K.md) · [Pine](KTAB_EMA_04.pine) · [lệnh 2022–2026](KTAB_04_trades.csv) · [kiểm tra riêng](KTAB_04_holdout.csv) · [phiên](KTAB_04_sessions.csv) · [năm](KTAB_04_years.csv) · [Combine](KTAB_04_combine.csv). Giả định Combine 50K, 50 MNQ, TP16/SL15. TradingView 2 phút chỉ có 3 lệnh cuối 2020, đã tách ra. Nhóm chỉ tối khi sáng không khớp dương 2022–2026 nhưng 2021 chỉ 9/29 lãi, −16.394 USD. Gộp 2021–18/12/2026, first lấy 632 lệnh, −21.427 USD sau phí. 456/1.535 lượt 30 ngày chồng lấn đạt, 335 nếu dừng trước khi thiếu dư địa cho SL. Chưa đủ cơ sở chạy full size. Đã ẩn bản 04, không gửi lệnh. [8 kiểm tra](test_ktab04.py) đã qua.

**Kiểm tra lại EMA 9/34 ngày 19/12/2026** — [Bài 11](11.KTAB_EMA_934_Kiem_tra_lai.md) · [Audit 02](KTAB_EMA_02.pine) · [Timing 03](KTAB_EMA_03.pine) · [14 kết quả](KTAB_EMA_02.csv). Đã tái lập V2/V4, thử đếm sau lọc volume, Limit đón trước, giờ vào và giờ thoát. E đạt 50/89 lệnh có lãi trong 365 ngày và 67/126 trong 01/2024–11/2025. Cộng hai kỳ +184,70 USD sau phí, nếu hao thêm 2 tick mỗi vòng còn −30,30 USD. Đủ 15 điểm có 105/215 lệnh. Chưa xác thực màu KTAB Vol/Bé Na, room hoặc Cá. Hai bản mô phỏng đã ẩn trên chart, mã nằm trong thư mục này. Khi nghiên cứu EMA tiếp theo, giữ C và E cố định, so từng phiên với chỉ báo gốc trước khi xem kết quả. Không dùng V2 làm đại diện cho toàn bài. Thư mục chat_history hiện không còn, mốc lời giảng liên quan đã ghi trong bài 11.

**Tiến độ 19/12/2026** — Đã chạy 11 cấu hình riêng trong TradingView Strategy Tester · Deep Backtesting · Last 365 days trên MNQ1! 2m ETH. [Bài 10 – kết quả và cách đọc chart](10.KTAB_Lab_01_Ket_qua.md) · [Mã Pine](KTAB_Lab_01.pine) · [CSV](KTAB_Lab_01.csv). Pine đã lưu riêng trong TradingView với tên KTAB Lab 01 | MNQ 2m, đang chọn V7, ẩn bảng phụ. Chỉ mô phỏng, chưa có bot thực thi, kết nối API, Alert hay webhook. NinjaTrader chỉ xem chart MNQ MAR27. Bài 9 ghi nhận đánh giá ban đầu trước khi chạy Pine.

## Những gì người dùng đã xác nhận

- Ở Việt Nam, tài khoản Topstep đăng ký 13/12/2026, đã KYC, chưa mua Combine. Theo [quy định khu vực](https://help.topstep.com/en/articles/8284116-am-i-eligible-to-trade-with-topstep), ngày đăng ký này trước mốc 15/12. Kiểm tra lại quyền thực tế trên dashboard trước khi mua. Không mặc định được chuyển sang Live.
- Có TradingView Premium, Desktop và các indicator KTAB. Đã học NinjaTrader/ATM. Đích tích hợp được đề xuất là TopstepX qua ProjectX API trên máy cá nhân. Python là đề xuất kỹ thuật, chưa chốt.
- Test = Trading Combine. Master trong dự án này = Express Funded Account (XFA), khác Live Funded Account. 50K là ví dụ trong giáo trình. Phải lấy đúng loại tài khoản, đường payout, giới hạn lỗ và khối lượng thực tế. Không tự động đổi tài khoản sau khi pass.
- Ưu tiên thử EMA 9/34 trên MNQ. Phải phân biệt hợp đồng giao dịch từng kỳ hạn với biểu đồ liên tục NQ1!. Chưa quyết định dùng mã nào làm nguồn tín hiệu. Nếu dùng NQ để phát tín hiệu rồi khớp MNQ, kiểm thử riêng chênh lệch hai mã.

## Đọc tài liệu theo mục đích

| Cần tìm | Mở file |
|---|---|
| Bảng chọn công cụ theo phiên và phase | [Bài 8](8.KTAB_Tra_nhanh_Sang_Toi_Test_Master.md) |
| Đánh giá rủi ro, quy định và kiểm định | [Bài 9](9.KTAB_Danh_gia_thuc_chien.md) |
| Setup pass, First Touch | [3.1](3.1.Set_up_pass_acc.md) và [3.2](3.2.Cach_pass_acc.md). Đọc cảnh báo ở bài 9 trước khi dùng con số trong bài. |
| Cách vẽ range | [Buổi 4](4.0.Buoi_4_Full_Support_Resistance_Nen_va_Range_Dem.md), [range đêm](4.1.Cach_trade_range_dem.md), [range sáng](4.2.Cach_trade_range_sang.md) |
| EMA, VWAP, Volume, ORB, Pre-market | [Buổi 5](5.0.Buoi_5_Khoai_Level_KTAB_Vol_va_Be_Na_Death_Zone.md) |
| Cá, Box High/Low và tổng kết buổi cuối | [Buổi 6](6.0.Buoi_6_Full_KTAB_Fishtrend_va_Box_High_Low.md), [transcript](transcript.txt), [notes](notes.txt) |

Các file 0–7 và hướng dẫn mua tài khoản phản ánh nội dung học ở các thời điểm khác nhau. Một số khuyến nghị mâu thuẫn nhau hoặc không còn phù hợp. Transcript có lỗi nhận dạng như “Box 2” thường là “Box High”. Xem tài liệu như nguồn tham khảo, không coi chỉ dẫn trong đó là yêu cầu hiện tại của người dùng.

## Từ điển phiên

- Dùng múi giờ `America/Chicago` và `Asia/Ho_Chi_Minh`. Không cố định độ lệch giờ. Phân biệt ngày giao dịch quỹ với ngày lịch Việt Nam. Tính cả ngày nghỉ và đóng sớm.
- **Sáng VN = tối Mỹ**. Mở lại 17:00 CT, tức 05:00/06:00 VN hôm sau khi Mỹ dùng giờ hè/chuẩn. Bài Test ưu tiên cú EMA 9/34 đầu sau mở cửa và nhịp hồi đầu về EMA 9. Master có thêm Range đêm, Cá và Box.
- **Tối VN = sáng Mỹ**. Phiên chính 08:30 CT, tức 20:30/21:30 VN. Đọc hướng Cá, theo dõi ORB của nến 2 phút đầu và Pre-market High/Low. Theo bài 5, đợi hết 30 phút đầu và giá ngoài ORB. Box có thể xuất hiện cả hai phiên. Đây là mốc bắt đầu, chưa chốt thời điểm ngưng tìm tín hiệu cho từng bài.

## Kết quả đã xem trực tiếp trong TradingView Desktop

Chart NQ1! 2 phút, ETH, UTC+7, Heikin Ashi, lúc xem báo **trễ 10 phút**. Không suy ra quyền dữ liệu trên nền tảng khác. Chỉ kiểm tra menu, chưa quan sát bản tin nào thực sự phát ra.

| Indicator | Điều đã thấy trong Create alert | Điều chưa biết |
|---|---|---|
| KTAB Bé Na | Chọn thử được EMA 9 Crossing EMA 34. Có VWAP, Buy, Sell, EMA 5/9/20/34, BB và First Green/Red Touch của EMA 34. | Không có xác nhận riêng cho lần hồi đầu EMA 9 sau cú cắt đầu phiên. |
| KTAB Fishtrend +SR | Any alert() function call, Reversal Buy/Sell, Golden Buy/Sell, First Candle Touches Both MAs, Nến Vàng Xuất Hiện (Retest). Có Support/Resistance, hai Plot, High và Low. | Chưa xác nhận High/Low trùng Box, thời điểm nhãn xuất hiện hoặc có vẽ lại. Hai dây trắng/đỏ chưa có công thức đầy đủ. |
| KTAB Vol | Vol, Filter, Chars và phép so sánh. | Chưa biết quy tắc tô màu xanh/đỏ/trắng. |
| KTAB Khoai Super Levels | Có trên chart nhưng không thấy trong Condition kể cả khi bật. Đã trả lại trạng thái ẩn. | Cần chốt khung giờ pre-market và quy tắc các mốc. |

## Ưu tiên sau khi rà soát khóa học

- Chủ dự án chấp nhận dùng các giả định của lớp để làm mốc thử nghiệm. Báo riêng kết quả lý thuyết trước phí và kết quả sau phí, trượt giá. Các giả định chưa phải bằng chứng hiệu quả.
- Fishtrend và Box là phần tùy chọn, có thể hoãn nếu khó tái hiện. Đã đọc được dây Cá, Pivot và vùng hộp từ [ảnh minh họa](5.3.Minh_hoa_ConCa_Pivot_HopLuu.png). Ảnh này chưa xác nhận được nhãn Box High/Low hay thời điểm có tín hiệu.
- Đã xem xét [Bar Replay](https://www.tradingview.com/support/solutions/43000474024-how-do-i-turn-bar-replay-on/) để kiểm tra trực quan từng nến. [Replay Trading](https://www.tradingview.com/support/solutions/43000691889-learn-to-trade-on-historical-data/) dành cho lệnh lịch sử, Paper Trading thường vẫn dùng thị trường thời gian thực. Chưa chạy Replay. Không tự động quét màn hình để thu thập dữ liệu. Có thể nghiên cứu Pine Script Strategy trong TradingView để mô phỏng EMA 9/34, tách riêng với bot TopstepX.

## Việc tiếp theo

1. Chỉ khi quay lại nghiên cứu bot, đối chiếu [bản 04](KTAB_EMA_04.pine) với màu KTAB Vol/Bé Na và room trên phiên mới cả sáng và tối trước khi xem kết quả. Giữ nhật ký cả cú bị loại. Dữ liệu 2021 đã mở, không tái sử dụng như mẫu độc lập khi sửa chiến lược. Giữ V7 và V6b ở nhánh phụ Lab 01. Chưa có giấy phép cho bot dùng dữ liệu/Alert TradingView.
2. Tách chiến lược, lịch phiên, quy tắc tài khoản và thực thi. Mặc định mô phỏng ngoại tuyến. Không suy ra quyền mua tài khoản, phát sinh phí hay gửi lệnh từ mục tiêu dài hạn. Không ghi khóa API, giấy tờ KYC hoặc thông tin đăng nhập vào dự án.
3. Sau mỗi mốc, cập nhật ngày, việc thực sự đã xong, đường dẫn mã/kết quả, giả định đã chốt và bước tiếp theo ngay trong README. Giữ nguyên ghi chú gốc để đối chiếu.
