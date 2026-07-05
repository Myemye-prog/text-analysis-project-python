input="Lorem ipsum dolor sit amet consectetur adipisicing elit. Tempore molestias officiis nesciunt modi mollitia a ullam totam animi deserunt ipsa?"
count=0
for i in input:
    if i==" " in input:
        continue
    else:
        count+=1

print(count)