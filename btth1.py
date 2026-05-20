
initial_amount = float(input('Nhập tổng số tiền ban đầu của hóa đơn: '))

giam_gia = 0
# số tiền giảm giá
if initial_amount > 500000 :
  giam_gia = initial_amount * 0.1 
else :
  giam_gia = 0 
  
print('--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---')
print(f'Số tiền được giảm giá là: {giam_gia} VNĐ')
print(f'Tổng số tiền khách phải trả: {initial_amount - giam_gia} VNĐ')
