try:
    with open("File/hello_text",'r') as f:
        content=f.read();
        print(content);
except FileNotFoundError as e:
    print(e)