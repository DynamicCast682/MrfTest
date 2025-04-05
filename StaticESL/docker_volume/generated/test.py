with open('test_input.raw', 'rb') as f:
  while chunk := f.read(1024):
    print(chunk[:10])