# 1-m
sozlar = ["python", "code", "java", "script", "html", "database"]

natija1 = list(filter(lambda x: len(x) > 4 and "e" not in x, sozlar))
print(natija1)

# 2-m
roy = [5, 12, 7, 24, 9, 16, 3, 18, 11]

natija2 = list(filter(lambda x: x % 2 == 0 and x > 10, roy))
print(natija2)

# 3-m
sites = ["site.com", "test.org", "blog.uz", "info.org", "web.net"]

natija3 = list(filter(lambda x: x.endswith(".org"), sites))
print(natija3)

# 4-m
sonlar = [12, 8, 24, 15, 36, 9, 48, 20, 72]

natija4 = list(filter(lambda x: x % 4 == 0 and x % 6 == 0, sonlar))
print(natija4)

# 5-m
royxat = [25, 13, 45, 102, 305, 77, 85, 100, 95]

natija5 = list(filter(lambda x: str(x).endswith("5"), royxat))
print(natija5)

# 6-m
sozlar2 = ["salom", "dunyo", "kitob", "oquvchi", "uy", "maktab"]

natija6 = list(filter(lambda x: len(x) % 2 == 1, sozlar2))
print(natija6)
