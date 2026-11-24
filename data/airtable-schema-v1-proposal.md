# Airtable V1 — Schema Proposal (chờ duyệt)

Status: DRAFT — chưa tạo base. Chỉ tạo sau khi được duyệt (setup-checklist bước 5).
Nguồn: mở rộng từ `data/airtable-schema.md` và `schemas/content.json`.
Base name đề xuất: `AI Business Lab`

## Nguyên tắc thiết kế
- 5 bảng giữ nguyên như V1; thêm field còn thiếu so với "Definition of done" trong AGENTS.md (QA result, publish status, approval, analytics sau đăng).
- Link ID Fiverr chỉ nằm ở bảng `Fiverr Links`; các bảng khác dùng Linked record, không gõ tay URL.
- Không có field nào cho phép "tự suy ra" số liệu: field chưa biết để trống (null), không điền 0.
- Mọi bài đăng cần người duyệt: có Status riêng cho bước này, agent không được tự chuyển sang PUBLISHED.

---

## 1. Topics
| Field | Type | Ghi chú |
|---|---|---|
| Topic_ID | Autonumber / Primary (`T-0001`) | |
| Topic | Single line text | |
| Keyword | Single line text | |
| Pillar | Single select | `AI Video/UGC`, `Faceless YouTube`, `AI Automation`, `AI Tools/Workflows`, `Outsourcing/Fiverr` (khớp config.json) |
| Search_Intent | Single select | `Informational`, `Comparison`, `How-to`, `Problem-solving`, `Buying` |
| Audience_Problem | Long text | |
| Demand_Score | Number (0–10, 1 decimal) | |
| Commercial_Intent_Score | Number (0–10) | |
| Fiverr_Fit_Score | Number (0–10) | |
| Content_Potential_Score | Number (0–10) | |
| Expertise_Fit_Score | Number (0–10) | |
| Competition_Advantage_Score | Number (0–10) | |
| Priority_Score | Formula | `D*0.20 + CI*0.25 + FF*0.20 + CP*0.15 + EF*0.10 + CA*0.10` (theo scoring-model.md); trả blank nếu thiếu score nào |
| Priority | Formula → text | `<5 Reject`, `5–6.9 Backlog`, `7–7.9 Test`, `≥8 Priority` |
| Status | Single select | `NEW`, `SCORED`, `APPROVED`, `IN_PRODUCTION`, `DONE`, `REJECTED` |
| Evidence | Long text | Nguồn + ngày xem; ghi "unknown" nếu không có |
| Risks | Long text | |
| Recommended_Fiverr_Service | Single line text | |
| Suggested_Link | Link → Fiverr Links | Có thể trống |
| Researched_Date | Date | |
| Content | Link → Content | Reverse link |

## 2. Fiverr Links
| Field | Type | Ghi chú |
|---|---|---|
| Link_ID | Primary (`FL-001`) | Agent chỉ dùng ID này |
| Service | Single line text | VD: video editing, voiceover |
| Destination_Type | Single select | `Category`, `Search`, `Gig`, `Seller`, `Homepage` |
| Fiverr_URL | URL | URL gốc đích đến |
| Affiliate_Link | URL | Chỉ lấy từ dashboard Fiverr chính thức |
| Audience_Intent | Long text | Khi nào dùng link này |
| CTA | Long text | CTA mẫu |
| Active | Checkbox | |
| Source | Single select | `Official dashboard` (mặc định), `Other` |
| Last_Checked | Date | |
| Verified_By | Single line text | Người xác minh |
| Content | Link → Content | Reverse link |

## 3. Content
| Field | Type | Ghi chú |
|---|---|---|
| Content_ID | Primary (`C-0001`) | |
| Created_Date | Created time | |
| Topic_Link | Link → Topics | |
| Pillar | Lookup từ Topic | |
| Topic / Keyword / Intent | Lookup từ Topic | |
| Commercial_Intent | Lookup từ Topic | |
| Hook | Long text | |
| Hook_Alternatives | Long text | 10 hook + điểm xếp hạng |
| Script | Long text | 35–55s |
| Visual_Plan | Long text (JSON) | Khớp `visual_plan` array trong content.json |
| CTA | Long text | |
| Monetization_Decision | Single select | `Fiverr link`, `No monetization` (bắt buộc chọn trước READY) |
| Fiverr_Link | Link → Fiverr Links (max 1) | Trống nếu `No monetization` |
| Monetization_Reason | Long text | Lý do ghi rõ khi không gắn link |
| Disclosure_Included | Checkbox | Có disclosure affiliate khi gắn link |
| QA_Result | Single select | `PASS`, `REVISE`, `BLOCK` (từ Content Reviewer) |
| QA_Notes | Long text | |
| Status | Single select | `DRAFT`, `READY_FOR_HUMAN_APPROVAL`, `APPROVED`, `REJECTED`, `PUBLISHED`, `ARCHIVED` |
| Approved_By | Single line text | |
| Approved_Date | Date | |
| Publish_Date | Date | |
| YouTube_URL | URL | |
| Other_Platform_URLs | Long text | |
| Views | Rollup (sum) | Từ Daily Analytics |
| Avg_Retention | Rollup (avg) | |
| Fiverr_Clicks | Rollup (sum) | |
| FTB | Rollup (sum) | First-time buyers |
| Commission_USD | Rollup (sum) | |
| Revenue_per_1K_Views | Formula | `IF(Views>0, Commission_USD / Views * 1000, BLANK())` |
| Winner | Single select | `Not evaluated` (mặc định), `Winner`, `Not winner` |
| Experiment | Link → Experiments | |
| Notes | Long text | |

## 4. Experiments
| Field | Type | Ghi chú |
|---|---|---|
| Experiment_ID | Primary (`E-001`) | |
| Hypothesis | Long text | |
| Variable | Single select | `Hook`, `Topic`, `CTA`, `Fiverr service`, `Length`, `Other` |
| Control | Link → Content | |
| Variant | Link → Content | |
| Start_Date / End_Date | Date | |
| Result | Long text | |
| Decision | Single select | `Pending`, `Adopt`, `Reject`, `Retest` |
| Approved_By | Single line text | Quyết định đổi chiến lược cần người duyệt |

## 5. Daily Analytics
| Field | Type | Ghi chú |
|---|---|---|
| Row_ID | Primary (formula `Date & Platform & Content_ID`) | |
| Date | Date | |
| Platform | Single select | `YouTube`, `TikTok`, `Instagram`, `Other` |
| Content | Link → Content | |
| Impressions | Number | Cần để biết đủ mẫu mới kết luận winner |
| Views | Number | |
| Avg_View_Duration_Sec | Number | |
| Retention | Percent | |
| Profile_Visits | Number | |
| Fiverr_Clicks | Number | |
| FTB | Number | |
| Commission_USD | Currency (USD) | |
| Data_Source | Single select | `Manual`, `YouTube Analytics`, `Fiverr dashboard` |

## Views đề xuất
- Topics: `Backlog` (5–6.9), `Test/Priority` (≥7), `Today's top 3`.
- Content: `Needs approval` (READY_FOR_HUMAN_APPROVAL), `Published – last 30 days`, `Winners`.
- Fiverr Links: `Active`, `Needs re-check` (Last_Checked > 30 ngày).
- Daily Analytics: nhóm theo Content, sắp xếp Date giảm dần.

---

## Điểm cần bạn quyết định
1. **Thêm field so với bản V1 cũ** (Impressions, Avg_View_Duration_Sec, QA_Result, Monetization_Decision, Approved_By…): đồng ý không?
2. **Điểm chủ đề**: lưu 6 điểm thành phần riêng (đề xuất) hay chỉ lưu 1 điểm tổng?
3. **Hoa hồng Fiverr**: Fiverr dashboard có xuất theo từng link/ngày không? Nếu không, `Commission_USD` sẽ nhập thủ công ở cấp ngày hoặc tuần, cần chốt trước khi tính Revenue/1K Views.
4. **Nền tảng**: chỉ YouTube ở V1, hay có Shorts/TikTok ngay từ đầu? (ảnh hưởng option `Platform`).
5. **Ngôn ngữ field**: giữ tiếng Anh như đề xuất (khớp agents/schema) hay cần bản tiếng Việt?

## Sau khi duyệt
1. Cập nhật `data/airtable-schema.md` theo bản đã chốt, thay file này.
2. Tạo base và 5 bảng trên Airtable (cần bạn kết nối/cấp quyền Airtable).
3. Nhập thử 1–2 dòng mẫu rõ ràng đánh dấu `TEST` để kiểm tra formula/rollup, rồi xóa.
