# Hướng dẫn dùng GitHub chi tiết cho nhóm 5 người (Traffic-VLLM)

> **Quy tắc vàng:** Nhóm chúng ta làm theo kiểu **cả 5 người cùng làm 1 nhiệm vụ** để so sánh chọn bản tốt nhất và soi lỗi chéo cho nhau.  
> Để không bao giờ bị ghi đè code của nhau, tuyệt đối không code trực tiếp lên `main` hay `dev`.

---

## 1. Hiểu nhanh 4 khái niệm trên GitHub
- **Repo (`Traffic-VLLM`):** Kho code chung của cả 5 người trên mạng.
- **Nhánh `main`:** Bản sạch đẹp cuối cùng để nộp thầy cô & chạy demo bảo vệ. *(Đã khóa, không ai được sửa thẳng vào đây).*
- **Nhánh `dev`:** Bàn làm việc chung. Cuối mỗi tuần, bản code của ai chạy ngon nhất sẽ được gộp vào `dev`.
- **Nhánh `exp/...` hoặc `task/...`:** Tờ giấy nháp riêng của bạn cho nhiệm vụ tuần này (VD: `exp/minh-tuan2`). Làm xong chọn bản ngon nhất gộp vào `dev` rồi xóa giấy nháp đi.

---

## 2. Thiết lập lần đầu trên web GitHub (Quang làm 1 lần)
1. Vào `https://github.com/Quang4907` $\rightarrow$ Tạo Repo mới tên **`Traffic-VLLM`** (chọn Private hoặc Public tùy nhóm, **KHÔNG tick** tạo README hay `.gitignore` vì trong máy đã có sẵn).
2. Mời 4 thành viên (`Minh`, `Hoài`, `Tuấn Anh`, `Thủy`):
   - Vào **Settings $\rightarrow$ Collaborators $\rightarrow$ Add people** $\rightarrow$ gõ email/username của 4 bạn $\rightarrow$ 4 bạn mở email bấm **Accept invitation**.
3. Khóa nhánh `main` để không ai lỡ tay push bậy:
   - Vào **Settings $\rightarrow$ Branches $\rightarrow$ Add branch protection rule**.
   - Ô *Branch name pattern*: gõ `main`.
   - Tick **`Require a pull request before merging`** $\rightarrow$ bấm **Create**.
4. Tạo Bảng việc chung (Kanban):
   - Vào tab **Projects $\rightarrow$ New project $\rightarrow$ Board** $\rightarrow$ đặt tên `Traffic-VLLM Weekly`.

---

## 3. Tải code về máy lần đầu (4 bạn còn lại làm 1 lần)
Mở Terminal trong VS Code (phím tắt `Ctrl + ~`) và gõ từng dòng:

```bash
# 1. Khai báo tên và email GitHub của bạn
git config --global user.name "Ten Cua Ban"
git config --global user.email "email_github_cua_ban@gmail.com"

# 2. Tải repo về máy (vào ổ E hoặc D tùy bạn)
git clone https://github.com/Quang4907/Traffic-VLLM.git
cd Traffic-VLLM

# 3. Chuyển sang nhánh dev để làm việc
git checkout dev
```

*(Nếu ngại gõ lệnh, bạn có thể tải **GitHub Desktop** — mọi thao tác đều bấm nút giống Google Drive).*

---

## 4. TẤT CẢ CÁC TRƯỜNG HỢP KHI LÀM VIỆC HÀNG NGÀY

### Trường hợp 1: Bắt đầu nhiệm vụ mới của tuần (5 người tạo 5 nhánh riêng)
Luôn kéo code mới nhất từ `dev` về trước, rồi mới tạo nhánh riêng của mình:
```bash
git checkout dev
git pull origin dev
git checkout -b exp/tenban-tuan2
```
*(Ví dụ: `exp/quang-tuan2`, `exp/minh-tuan2`, `exp/hoai-tuan2`, `exp/tuananh-tuan2`, `exp/thuy-tuan2`)*.

### Trường hợp 2: Code xong, đẩy lên GitHub để cả nhóm xem & chấm điểm
```bash
git status                              # Xem mình đã sửa file nào
git add .                               # Đóng gói toàn bộ file vừa sửa
git commit -m "tuan2: xong trigger va cham"
git push -u origin exp/tenban-tuan2     # Đẩy nhánh của mình lên mạng
```
- Lúc này cả 5 nhánh đều nằm trên GitHub, không ai đụng ai!
- Cuối tuần họp nhóm, cả 5 người mở từng nhánh lên chạy thử trên cùng bộ clip mẫu để xem lỗi của nhau.

### Trường hợp 3: Chọn ra bản tốt nhất để gộp vào `dev` (Pull Request)
Giả sử tuần này bản trên nhánh `exp/minh-tuan2` chạy chuẩn nhất:
1. Lên web GitHub $\rightarrow$ tab **Pull requests** $\rightarrow$ bấm **New pull request**.
2. Chọn **cẩn thận 2 ô trên cùng**:
   - `base:` **`dev`** *(Tuyệt đối không chọn `main`!)*
   - `compare:` **`exp/minh-tuan2`**
3. Bấm **Create pull request** $\rightarrow$ 1 bạn khác vào kiểm tra lại rồi bấm **Merge pull request** $\rightarrow$ **Confirm merge** $\rightarrow$ bấm **Delete branch**.

### Trường hợp 4: Lấy bản code vừa gộp về máy của 4 bạn còn lại
Sau khi bản tốt nhất đã được gộp vào `dev`, tất cả chạy 2 lệnh này để đồng bộ lại mặt bằng chung cho tuần sau:
```bash
git checkout dev
git pull origin dev
```

### Trường hợp 5: Đang code dở trên nhánh riêng, muốn lưu tạm rồi tắt máy
```bash
git add .
git commit -m "wip: dang code do phan tinh van toc"
git push -u origin exp/tenban-tuan2
```
Hôm sau mở máy cứ code tiếp trên nhánh đó, xong hết mới báo nhóm review.

### Trường hợp 6: BỊ XUNG ĐỘT CODE (Merge Conflict)
Khi 2 người cùng sửa 1 dòng trong 1 file, Git sẽ báo `CONFLICT` và bôi đỏ file đó trong VS Code:
1. Mở file bị đỏ trong VS Code, tìm chỗ có chữ `<<<<<<< HEAD`, `=======`, `>>>>>>> dev`.
2. Nhìn ngay phía trên dòng đó bấm chọn 1 trong 3 nút của VS Code:
   - **Accept Current Change** (giữ code của bạn)
   - **Accept Incoming Change** (lấy code của nhóm)
   - **Accept Both Changes** (giữ cả 2)
3. Bấm lưu (`Ctrl + S`), rồi gõ:
   ```bash
   git add .
   git commit -m "fix conflict"
   git push
   ```

### Trường hợp 7: Lỡ sửa hỏng code trên máy khi CHƯA `commit`
- Khôi phục lại 1 file về nguyên trạng ban đầu:
  ```bash
  git checkout -- ten_file_bi_hong.py
  ```
- Khôi phục toàn bộ thư mục về lúc vừa pull:
  ```bash
  git reset --hard HEAD
  ```

### Trường hợp 8: Lỡ code nhầm thẳng vào nhánh `dev` (chưa push)
Cứu ngay bằng cách chuyển phần vừa sửa sang một nhánh mới:
```bash
git checkout -b exp/tenban-cuu-code
git push -u origin exp/tenban-cuu-code
```

### Trường hợp 9: Lỡ đẩy nhầm video `.mp4` hoặc model `.pt` > 100MB lên GitHub
- Nếu chưa push nhưng đã commit file nặng, báo Chủ nhiệm hỗ trợ reset commit trước khi push.
- **Phòng bệnh:** File `.gitignore` trong repo đã chặn sẵn `*.mp4`, `*.pt`, `.env`, `venv/`. Tuyệt đối không xóa các dòng trong `.gitignore`.
