"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


class SellerRanking:
    def __init__(self):
        # entries giữ thứ tự xếp hạng; positions giúp tra thứ hạng hiện tại O(1).
        self.entries = []
        self.positions = {}

    @staticmethod
    def _comes_before(first, second):
        """Điểm cao hơn đứng trước; nếu bằng điểm thì mã nhỏ hơn đứng trước."""
        first_code, first_rating = first
        second_code, second_rating = second
        return first_rating > second_rating or (
            first_rating == second_rating and first_code < second_code
        )

    def _find_insertion_index(self, entry):
        """Tìm vị trí bằng tìm kiếm nhị phân, O(log n) phép so sánh."""
        low, high = 0, len(self.entries)
        while low < high:
            middle = (low + high) // 2
            if self._comes_before(self.entries[middle], entry):
                low = middle + 1
            else:
                high = middle
        return low

    def _insert_entry(self, entry):
        """Chèn bằng dịch phần đuôi danh sách; không dùng list.insert()."""
        index = self._find_insertion_index(entry)
        self.entries.append(entry)
        for position in range(len(self.entries) - 1, index, -1):
            self.entries[position] = self.entries[position - 1]
        self.entries[index] = entry
        for position in range(index, len(self.entries)):
            self.positions[self.entries[position][0]] = position

    def add(self, code, rating):
        """Thêm shop mới với điểm rating (0 đến 5); trả về thông báo."""
        code = normalize(code)
        if not is_valid_code(code):
            return f"Mã không hợp lệ: {code}"
        if not isinstance(rating, (int, float)) or not 0 <= rating <= 5:
            return f"Điểm không hợp lệ: {rating}"
        if code in self.positions:
            return f"Shop đã có: {code}"

        self._insert_entry((code, rating))
        return f"Đã thêm {code}: {rating} sao"

    def update(self, code, rating):
        """Đổi điểm của shop đã có, giữ bảng đúng thứ tự; trả về thông báo."""
        code = normalize(code)
        if not isinstance(rating, (int, float)) or not 0 <= rating <= 5:
            return f"Điểm không hợp lệ: {rating}"
        if code not in self.positions:
            return f"Không có shop {code}"

        old_index = self.positions[code]
        old_rating = self.entries[old_index][1]
        # Xóa trước khi chèn lại để shop không bị nhân đôi và giữ nguyên số lượng.
        self.entries.pop(old_index)
        del self.positions[code]
        for position in range(old_index, len(self.entries)):
            self.positions[self.entries[position][0]] = position

        self._insert_entry((code, rating))
        return f"Đã cập nhật {code}: {old_rating} -> {rating} sao"

    def top(self, k):
        """List k dòng đầu bảng dạng "1. SL103 4.9 sao"; k <= 0 trả về []."""
        if k <= 0:
            return []
        limit = min(k, len(self.entries))
        return [
            f"{index + 1}. {code} {rating} sao"
            for index, (code, rating) in enumerate(self.entries[:limit])
        ]

    def rank_of(self, code):
        """Thông báo hạng của shop dạng "SL103 đứng thứ 2/4"."""
        code = normalize(code)
        if not is_valid_code(code) or code not in self.positions:
            return f"Không có shop {code}"
        return f"{code} đứng thứ {self.positions[code] + 1}/{len(self.entries)}"


if __name__ == "__main__":
    ranking = SellerRanking()
    for code, rating in (("SL101", 4.6), ("SL102", 4.9), (" sl103 ", 4.6), ("SL1A4", 4.0),
                        ("SL104", 5.3), ("SL101", 3.0), ("SL105", 3.8)):
        print(ranking.add(code, rating))
    print("\n".join(ranking.top(3)))
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4.0))
    print(ranking.rank_of("sl103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))
