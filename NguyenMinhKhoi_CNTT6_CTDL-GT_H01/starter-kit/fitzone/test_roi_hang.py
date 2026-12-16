"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục fitzone: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_hoi_vien_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("GY-111")
    q.enqueue("GY-222")
    q.enqueue("GY-333")
    
    # Cho hội viên cuối rời hàng
    kq = q.roi_hang("GY-333")
    assert kq is True
    
    # Thêm 1 hội viên mới và kiểm tra thứ tự toàn bộ hàng
    q.enqueue("GY-444")
    assert q.to_list() == ["GY-111", "GY-222", "GY-444"]
    assert q.size() == 3


def test_roi_hoi_vien_dau_hang():
    q = LinkedQueue()
    q.enqueue("GY-111")
    q.enqueue("GY-222")
    
    # Cho hội viên đầu rời hàng
    kq = q.roi_hang("GY-111")
    assert kq is True
    
    # Kiểm tra hội viên được dequeue() tiếp theo và kích thước hàng
    assert q.dequeue() == "GY-222"
    assert q.size() == 0