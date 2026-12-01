# TODO Найдите количество книг, которое можно разместить на дискете
inf_volume = 1.44
numbers_of_pages = 100
numbers_of_lines = 50
numbers_of_characters = 25
storage_code = 4

book_size = numbers_of_pages * numbers_of_lines * numbers_of_characters * storage_code
disk_size = inf_volume * 1024 * 1024
count_of_books = int(disk_size // book_size)

print("Количество книг, помещающихся на дискету:", count_of_books)
