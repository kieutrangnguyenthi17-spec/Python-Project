# Viết chương trình tính giá tiền dịch vụ taxi. Giá thành dịch vụ taxi bao gồm chi phí cơ sở là 4USD và cộng thêm
# 0.25USD cho mỗi 140m di chuyển. Viết một chương trình có đầu vào là quãng đường di chuyển (tính theo km)
# sau đó trả về giá dịch vụ cho quãng đường đó. Viết một chương trình chính (main) để minh họa hàm vừa xây
# dựng. Lưu ý: vì giá vé có thể thay đổi, hãy định nghĩa một hằng số qui định giá cơ sở để có thể linh hoạt cho các
# trường hợp giá thành tăng.
CPCS=4
CPCT=0.25
def DV(s):
    count=s/0.14
    return CPCS+count*CPCT
def main():
    s=int(input("Nhập quãng đường(km): "))
    print("Giá dịch vụ taxi:",DV(s),"USD")
main()
