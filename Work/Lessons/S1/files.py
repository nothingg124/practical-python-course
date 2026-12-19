f = open('foo.txt', 'rt')  # reading
g = open('bar.txt', 'wt')  # writing

data = f.read()

maxbytes = 100
data = f.read([maxbytes])  # read only up to maxbytes bytes, returns a string

g.write('some text')

f.close()
g.close()
# need to be closed

filename = 'bar.txt'
with open(filename, 'rt') as file:
    # use the file
    # ...
    # no need to close explicitly
    pass

with open('foo.txt', 'rt') as file:
    data = file.read()
    # 'data' is a string with all the text in 'foo.txt'

with open(filename, 'rt') as file:
    for line in file:
        # process the line
        pass

# write string data
with open('outfile', 'wt') as out:
    out.write('Hello World\n')

# redirect the print function
with open('outfile', 'wt') as out:
    print('Hello World', file=out)
