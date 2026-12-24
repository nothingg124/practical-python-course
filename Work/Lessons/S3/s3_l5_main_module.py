# main functions
# python has no main function or method

# instead, there is a main module
# whatever file given to interpreter is main

# __main__ check
# if __name__ == '__main__':
    # only ran if running as main program
    # statements
# statements inside the if are the main program

# main vs lib imports
# any python file either runs as main or as a library import

# __name__ is the name of the module
# only set to __main__ if it is the main. 
# if check prevents main code from executing as an import

# cl args
# cl is a list of text strings
# text strings found in sys.argv

# stdio are fiels that work the same as normal files
# print to sys.stdout
# input is read from sys.stdin
# erros to sys.stderr

# env variable set in the shell
# os.environ is a dict that has these values

# program exit handled through exceptions
# raise SystemExit(exitcode)

# #! line can launch a script as python

# script template
import math

def spam():
    pass

def idk():
    pass

#main
def main(argv):
    # parse clargs, env, etc
    pass

if __name__ == '__main__':
    import sys
    main(sys.argv)

    