atm_vault_balance = 50000000
user_account_balance = 10000000

def validate_positive(amount):
    try:
        amount = int(amount)
        if amount > 0:
            return True
        return False
    except:
        return False

def display_balances():
    print(f'''--- SỐ DƯ TÀI KHOẢN ---
Tài khoản của bạn: {user_account_balance:,} VND
(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND''')

def deposit_money(amount):
    global atm_vault_balance, user_account_balance
    atm_vault_balance += amount
    user_account_balance += amount

def check_withdrawal_rules(amount):
    real_amount = 1100 + amount
    if real_amount > user_account_balance:
        return 'INSUFFICIENT_FUNDS'
    elif real_amount > atm_vault_balance:
        return 'ATM_OUT_OF_CASH'
    else:
        return 'OK'

def execute_withdrawal(total_deduction, amount_to_dispense):
    global atm_vault_balance, user_account_balance
    atm_vault_balance -= total_deduction
    user_account_balance -= amount_to_dispense
    print(f'''Phí giao dịch: 1,100 VND
Bạn đã rút thành công {total_deduction} VND.
Số dư tài khoản còn lại: {user_account_balance} VND.''')

def menu():
    while True:
        choice = input('''============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================
Vui lòng chọn giao dịch (1-4): ''')
        match choice:
            case '1':
                display_balances()
            case '2':
                print('--- NẠP TIỀN ---')
                deposit_amount = input('Nhập số tiền muốn nạp: ')
                if validate_positive(deposit_amount):
                    deposit_amount = int(deposit_amount)
                    deposit_money(deposit_amount)
                    print(f'Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance} VND')
                else:
                    print('Gia dịch thất bại! Số tiền không hợp lệ')
            case '3':
                print('--- RÚT TIỀN ---')
                withdrawal_amount = input('Nhập số tiền cần rút: ')
                if validate_positive(withdrawal_amount):
                    withdrawal_amount = int(withdrawal_amount)
                    if withdrawal_amount % 50000 == 0:
                        print('Giao dịch đang xử lý...')
                        check_result = check_withdrawal_rules(withdrawal_amount)
                        if check_result == 'INSUFFICIENT_FUNDS':
                            print('Giao dịch thất bại: Số dư không đủ để rút tiền')
                        elif check_result == 'ATM_OUT_OF_CASH':
                            print('Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ')
                        else:
                            execute_withdrawal(withdrawal_amount, withdrawal_amount + 1100)
                    else:
                        print('Số tiền rút phải là bội số của 50,000')
                else:
                    print('Số tiền rút phải là bội số của 50,000')
            case '4':
                print('Kết thúc chương trình')
                break
            case _:
                print('Lựa chọn không hợp lệ')
menu()