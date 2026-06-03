inventory_stock = 100
total_revenue = 0
discount_price = 0

def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    return inventory_stock

def check_quantity(amount):
    global inventory_stock
    if amount > inventory_stock:
        print('Số lượng hàng trong kho không đủ')
        return main()
    else:
        inventory_stock -= amount

def caculate_price(quantity,price):
    global discount_price
    global total_revenue
    total_price = quantity * price
    if total_price >= 1000:
        discount_price = total_price * 0.1
    else:
        discount_price = total_price
    final_total_price = discount_price / 8
    total_revenue += final_total_price
    return final_total_price

def add_amount():
    add_input = int(input('Nhập số lượng muốn thêm: '))
    add_stock(add_input)
    print('Tồn kho hiện tại',inventory_stock)
    
def sell_product ():
    global discount_price
    global total_revenue
    amount_sell = int(input('Nhập số lượng muốn bán: '))
    check_quantity(amount_sell)
    price_of_one = float(input('Nhập số tiền đơn giá: '))
    caculate_price(amount_sell,price_of_one)
    
    print('--Bán hàng--')
    print('Hóa đơn chi tiết')
    print(f'Số lượng:{amount_sell} | Đơn giá:{price_of_one}')
    print(f'Tạm tính:{amount_sell * price_of_one}')
    print(f'Giảm giá (10%): {discount_price}')  
    print(f'Thuế VAT(8%): {discount_price / 8 }')
    print(f'Tổng thanh toán: {total_revenue}')

def display_global():
    global inventory_stock
    global total_revenue
    
    print(f'Báo cáo kinh doanh')
    print(f'Tồn kho hiện tại: {inventory_stock} sản phẩm')
    print(f'Tổng doanh thu: {total_revenue}')
    

def main():
    while True:
        print('\n========== TECHSTORE MANAGEMENT SYSTEM ==========')
        print('1. Nhập thêm hàng vào kho')
        print('2. Bán hàng (Tính toán hóa đơn)')
        print('3. Xem báo cáo tổng quan')
        print('4. Thoát chương trình')
        print('=================================================')
        Choice = input('Nhập lựa chọn của bạn: ')
        match Choice:
            case '1':
                add_amount()
            case '2':
                sell_product()
            case '3':
                display_global()
            case '4':
                print('Thoát chương trình!')
                break
            case _:
                print('Vui lòng nhập lại lựa chọn!')
main()