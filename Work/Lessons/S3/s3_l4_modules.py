# modules and import
# import statement

# namespace -> collection of named values
# all the global variables and functions defined in the source file
# module name is used as a prefix
# modulke name tied to file name (foo -> foo.py)

# global definitions
# everything in the global scope is what populates the module namespace

# modules as environments
# modules form enclosing environments
# global variables are always bound to the enclosing module (same file)

# module execution
# When a module is imported, all of the statements in the module execute 
# one after another until the end of the file is reached.\
# The contents of the module namespace are all of the global names that are still defined 
# at the end of the execution process. 
# If there are scripting statements that carry out tasks
#  in the global scope (printing, creating files, etc.) you will see them run on import.

# import as statement
# import math as m
# renames the module for that one file

# from module import
# selects stuff out of a module and makes them available locally
# useful because you don't need to use the prefix for module

# comments in importing
# import always executes the entire file
# import as only changes locally
# from still loads the entire module behind the scenes

# module loading
# sys.modules is a dict of all loaded modules

# locating
# Python consults sys.path path list when looking for modules
# sys.path is a list and things can be appended
# 
