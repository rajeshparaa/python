names=["alice", None, "bob", "", "charlie", "  "]

clean_names=[]

for name in names:
    if name is None or name.strip()=="":
        continue
    clean_names.append(name.strip().upper())
    print(clean_names)
    