import os

from glob import glob

path = str(input("경로: "))
format = str(input("확장자: "))
name = str(input("바꿀 이름: "))

cnt = 0
for file in glob(os.path.join(path, '*.' + format), recursive=True):
    cnt += 1
    os.rename(file, os.path.join(os.path.dirname(file), name + str(cnt) + '.' + format))
