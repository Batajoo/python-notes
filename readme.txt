Data types:
int 0 
str 'Tim', "Hello", '1', r'asd'=> raw string
    no char type - chararacter is string with size 1
    multiline text = """ """
    if two string literals are placed together it will concatenate
        -> 'this is' ' a example'
        -> ('this is')
            (' a example')
    str are indexed 
        word[-1] -> last char
        word[-2] -> second last char
        word[0] -> first char
    slicing is supported
        word[0:2] -> [included: excluded]
        word[:2] -> [beginning: excluded]
        word[4:], word[-2,0] -> [included: end]
        s[:i] + s[i:] = s -> as one term is not exluded 

        +---+---+---+---+---+---+
        | P | y | t | h | o | n |
        +---+---+---+---+---+---+
        0   1   2   3   4   5   6
        -6  -5  -4  -3  -2  -1
        
        if len(str) == 4
        word[32] -> this will give index error
        word[4:32] -> error handled like if nothing just empty string or just remaining string only
    strings are immutable
        word[0] = 'J' -> error
        just create a new string and store it
    len() function return the length of the string
        len(s)

bool True, False, 
float 0.34 1.23 

List 
    -> indexed items, negative index allowed
    -> slicing returns a new list
    -> supports concatenatation
    -> lists are mutable
    -> list.append(): to add values to the end of the list
    -> id(obj) : returns the reference id of the oj
    -> slicing 
        - it retuns a shallow copy of that list but the new obj is returned so its reference with the initial list is diff
        - assignment is possible in list
            letters[2:5] = [1,2,3] => replace
            letters[2:5] = [] => remove
            letters[:] = [] => clear all 
    -> len() : to find the size of the list

Tuple
    -> position = (2,3) : in regular brackets

only _ with small case letter for naming conversion

input value: name = input();

operators: + - / * ** // % 

conversion of type: int(num1) -> changes to int

conditions: < > == != >= <= return either True or False

ascii : ord()

comparision: and or not

nested conditions:

loops: 
    for loop : for x in range(start, stop, step)
    while loop: while(True):

str methods:
    -> text.strip() : remove whitespaces
    -> len(text) : returns int size of string
    -> text.lower() : returns all lowercase of the word
    -> text.upper() : returns all uppercase of the word
    -> text.split() : returns a list by dividing using the delimiter
    -> text.find() : find chars or string in string 
    -> text.count() : counts the num of iteration of the char in str or list

slice operator:
    -> text[start:stop:step] : [included: excluded: step]
    -> strList[1:1] = ['villan'] (assignment only works with iterable datatypes like string or list)
    
functions:
    def functionName:
        pass

reading from file:
    file = open('text.txt', 'r')
    file.readlines() : returns list

    # removing \n for the file
    for line in f:
    if line[-1] == '\n':
        newList.append(line[:-1])
    else:
        newList.append(line)

        or

    for line in f:
    newList.append(line.strip())

writing to file:
    file = open('text.txt', 'w')
    file.write("This is how\nYour write in file")

range function:
    returns a iterable obj not list
    list(range(start, stop, step))
    sum(range(4))

else with loops: similar to else with try

pass statement: does nothing but in function ... is used

match case:
    class Point:
        def __init__(self, x, y):
            self.x = x
            self.y = y

    def where_is(point):
        match point:
            case Point(x=0, y=0):
                print("Origin")
            case Point(x=0, y=y):
                print(f"Y={y}")
            case Point(x=x, y=0):
                print(f"X={x}")
            case Point():
                print("Somewhere else")
            case _:
                print("Not a point")

    -> match does not required __eq__ method in class to compare
        it checks the type of the obj first and looks at the attribute specified in the pattern

    -> match with if clause

        match point:
        case Point(x, y) if x == y:
            print(f"Y=X at {x}")
        case Point(x, y):
            print(f"Not on the diagonal")
    
    -> enums and match

        from enum import Enum, auto

        class Color(Enum):
            RED = auto()
            GREEN = auto()
            BlUE = auto()

        temp = Color.BlUE

        match temp:
            case Color.RED:
                print("This is red")
            case Color.BlUE:
                print("This is blue")
            case Color.GREEN:
                print("This is green")
            case _:
                print("Invalid")


print without newline => print(a, end=" " )


functions in python:
    def funcName():
        pass
    -> local symbol table, global symbol table
    -> inside each scope it create a new symbol table so outer variables are not accessed
    -> function scoping follows LEGB rule
        L = local (inside the function only) -> changable by default
        E = enclosing (inside an outer function) -> nonlocal
        G = global (outside all functions) -> global
        B = built-in (inside python itself) -> can't change
    -> python doesn't allow assignment in global declaration
        global X
    -> nonlocal cannot bind global variables even if it was a enclosing but changed to global using keyword
    -> argument passing is call by value but for obj it copies the reference not the obj itself
        reference = objs, arrays, functions
    -> function without return value return None
    -> return
        return without value = None 
    -> Default Argument Values
        def ask_ok(prompt, retries=4, reminder='Please try again!'):
            pass
        - default values are evaluated at the point of function definition in the defining scope
        - default values are evaluated only once so mutable object like list, dictionary makes a difference
            def f(a, L=[]):
                L.append(a)
                return L

            print(f(1))
            print(f(2))
            print(f(3))

            // result
            [1]
            [1,2]
            [1,2,3]

            - to prevent this write the function like this
            def f(a, L=None):
                if(L is None):
                    L=[]
                L.append(a)
                return L
        - positional args can not come after keyword args
        - special parameters
            - **name: contains dictionary of all keyword arg and *name: contains tuple of all the positional args
                - order of keyword args is preserved in **name
                - / after is position or keywork args, * after is keyword args only and both are optional
                    def f(pos1, pos2, /, pos3, pos4, *, pos5, pos6):
                        print(pos1, pos2, pos3, pos4, pos5, pos6)

                    f(1,2,3,pos4=4,pos5=5, pos6=6)
            - positional only parameters (before / )
                def f2(pos1,/):
                    print(pos1)
            - keywords only args (after * )
                def f2(*,pos1):
                    print(pos1)
            - By default: positional or keywords args accepted
            - cannot have two args with same name
            // This will give error
            def foo(name, **kwds):
                return 'name' in kwds

            print(foo(1, **{"name":"hi"}))

            - arbitary argument lists
                def write_multiple_items(file, separator, *args):
                    file.write(separator.join(args))
            - unpacking argument lists
                args=[3,6]
                list(range(*args)) or list(range(*[3,6]))

                def parrot(voltage, state='a stiff', action='voom'):
                    print("-- This parrot wouldn't", action, end=' ')
                    print("if you put", voltage, "volts through it.", end=' ')
                    print("E's", state, "!")

                d = {"voltage": "four million", "state": "bleedin' demised", "action": "VOOM"}
                parrot(**d)
            
            -lamda expressions
                - uses lamda keyword
                - restricted to single expression
                - syntax
                    lamda arguments: expression
                - 
                    def make(n):
                        return lambda x: x+n

                    f = make(2)
                    print(f(3))

                    or 

                    someList.sort(key=lambda pair: pair[1])
            - documentation string
                def make(n):
                    """This is just a document string
                    
                    this function does literally nothing
                    """
                    return lambda x: x+n
            - function annotations
                -stored in __anotations__
                -parameter annotation defined by colon :
                -return annotation defined by a literal ->
                -
                    def f(ham: str, eggs: str = 'eggs') -> str:
                        print("Annotations:", f.__annotations__)
                        print("Arguments:", ham, eggs)
                        return ham + ' and ' + eggs

                    f('spam')
                -
                🧩 Indentation: Use 4 spaces, no tabs.

                📏 Line length: Keep lines ≤ 79 characters.

                ↔️ Blank lines:

                Separate functions & classes with blank lines.

                Use blank lines inside functions for logical sections.

                💬 Comments:

                Put comments on their own line when possible.

                Keep them clear and useful.

                📄 Docstrings:

                Use triple quotes """ to document functions, classes, and modules.

                ➕ Spaces:

                Use spaces around operators and after commas.

                Don’t use spaces inside parentheses/brackets.

                Example: ✅ a = f(1, 2) + g(3, 4)

                🧱 Naming conventions:

                Classes → UpperCamelCase

                Functions & variables → lowercase_with_underscores

                First argument in methods → always self

                🌍 Encoding:

                Use UTF-8 or ASCII.

                Avoid fancy/non-ASCII characters in code.

                👀 Readability first:

                Write code that’s easy for others to read and maintain.


in , not in : check if a certain value is in a sequence

- modules : import fileName

- Try and Except: 
    try:
        number = int(text)
        print(number)
    except ValueError:
        print("Invalid username")

- class and object
    class Dog(object):
        def __init__(self, name, age):
            self.name = name
            self.age = age

            print("nice your made a dog")

        def speak(self):
            print("Hi i am", self.name, self.age)

        def add_weight(self, weight):
            self.weight = weight
    tim = Dog("Tim", 20)
    tim.speak()

    classes store its data in dictionary so it is runtime or dynamic 

- Data Structures
    - list
        -list.append(x): adds item to the end of the list, a[len(a):] = [x]
        -list.extend(iterable): extends the list by appending items from iterable, a[len(a):] = iterable
        -list.insert(i, x): i->index where to insert, x-> value to insert
        -list.remove(x): x-> value to remove (if value not found then raises ValueError)
        -list.pop([i]): [i] -> is optional and is the index of the removed value
                                (if index not found then raises IndexError)
        -list.clear(): removed all items from the list, del a[:]
        -list.index(x[,start[,end]]): returns index of the first occurrence of X
                                        start and end are slice like search range
                                        (if not found such items, ValueError raises)
        -list.count(x): returns the num of times x appears
        -list.sort(*, key=None, reverse=False): sorted list
        -list.reverse(): reverses the list
        -list.copy(): returns a shallow copy of list, a[:]
    
    - deque
        -deque.append(x)
        -deque.appendleft(x)
        -deque.extend(x)
        -deque.extendleft(x)
        -deque.pop()
        -deque.popleft()
        -deque.count(x)
        -deque.copy()
        -deque.clear()
        -deque.remove(value)
        -deque.reverse()
        -deque.rotate(n=1)
        -deque.index(x[,start [,stop]])
        -deque.insert(i, x)
        -deque.maxlen

    - list comprehension
        -eg:
            squares = [x**2 for x in range(10)]
            temp2 = {x for x in sqaures} (set)
            temp3 = (x for x in squares) (generator)
            temp4 = [n for n in nums if n > 0]
            temp5 = ["even" if n%2==0 else "odd" for n in nums]
            temp5 = [element for elements in list for element in element if element != ""]
    
    - nested list comprehension 
            [[row[i] for row in matrix] for row i range(4)]
            - example:
                matrix = [
                    [1, 2, 3, 4],
                    [5, 6, 7, 8],
                    [9, 10, 11, 12],
                ]

                transpose = []

                for i in range(len(matrix[0])):
                    temp_row = []
                    for row in matrix:
                        temp_row.append(row[i])
                    transpose.append(temp_row)

                print(transpose)

                transpose_2 = []

                for i in range(4):
                    transpose_2.append([row[i] for row in matrix])

                print(transpose_2)

                transpose_3 = [[row[i] for row in matrix] for i in range(4)]
                print(transpose_3)

                print(list(zip(*transpose_3)))
                print(*transpose_3)
    - del statement
        a = [1,2,3,4,5]
        del a[0]
        del a[2:4]
        del a[:]
        del a -> but this will cause referencing error as a will be not defined
    
    - Tuples and Sequences
        - tuples are immutable and hashable
        - (1) : int but (1,) or 1 is tuple
        - () : empty tuple
        - unpacking:
            another_t = (1,2,3,t)
            (x,e,_,_) = another_t
        - just two methods count and index

    - Sets (pcard)
        - unordered collection with no duplicate elements
        - {} or set() function for construction
        - but {} create a dictionary, not empty set
        - membership testing is using keyword "in"
        - a - b: letters in a but not in B
        - a | b: letter in a or b or both
        - a & b: letter in a and b both
        - a ^ b: letter in a or b but not both
        - sets elements like dictionary keys much be hashable
        - supports set comprehensions
        - opertions in set instances
            (for set and forzenset)
            - len(s)
            - x in s : membership testing
            - x not in s: non-membership testing
            - isdisjoint(other, /)
            - issubset(other, /)
                - set <= other
                - set < other
            - issuperset(other, /)
                - set >= other
                - set > other
            - union(*others)
                - set | other | ...
            - intersection(*others)
                - set & other & other
            - difference(*others)
                - set - other - ...
            - symmetric_difference(other, /)
                - set ^ other 
            - copy()

            (for set and not forzenset)
            - update(*others)
                - set |= other
            - intersection_update(*others)
                - set &= other & ...
            - difference_update(*others)
                - set -= other | ...
            - symmetric_difference_update(other, /)
                - set ^= other
            - add(elem, /)
            - remove(elem, /)
            - discard(elem, /)
            - pop()
            - clear()


        - non opertor versions can take any iterable as argument where as the operator base requires both to be set

    - Dictionaries
        - key can be string, number and tuples (without any mutable object directly or indirectly)
        - empty dictionary = {}
        - use "del" to delete key value pairs
        - if key not found raises KeyError, to avoid this error use "get()", return None
        - list(d) : gives list of dictionary key 
        - sorted(d) : gives sorted list of dictionary keys
        - use "in" : to check if key exists or not
        - constructors:
            class dict(**kwargs)
            class dict(mapping, /, **kwargs)
            class dict(iterable, /, **kwargs)

        - ways to create dictionaries:
            - {key: value}
            - dict comprehension: {x: x**2 for x in range(10)}
            - dict comstructor: 
                - dict()
                - dict([('foo', 100),('bar',200)])
                - dict(foo=100, bar=200)
            -   If no positional argument is given, an empty dictionary is created. If a positional argument is given and it defines a keys() method, 
                a dictionary is created by calling __getitem__() on the argument with each returned key from the method. Otherwise, the positional argument must be an iterable object. 
                Each item in the iterable must itself be an iterable with exactly two elements. The first element of each item becomes a key in the new dictionary, and the second element the corresponding value. 
                If a key occurs more than once, the last value for that key becomes the corresponding value in the new dictionary.
                If keyword arguments are given, the keyword arguments and their values are added to the dictionary created from the positional argument. If a key being added is already present, the value from the
                keyword argument replaces the value from the positional argument.
            - "==" compares key:value pairs only of same keys other comparison raises TyepError
            - methods:
                - list(d): return lists of keys
                - len(d): returns nums of items 
                - d[key]: return value of d, if not raises KeyError
                    - subclass of dict has __missing__(self, key)
                        class Counter(dict):
                            def __missing__(self, key):
                                return 0
                            
                        c = Counter()
                        print(c[0])
                        c['red'] += 1
                        print(c)
                - del d[key]: remove d[key] for raises KeyError
                - key in d: True or False
                - key not in d: True or False
                - iter(d): returns iterator over the keys of the dictionary
                    it = iter(d.values())
                    next(it)
                - clear()
                - copy()
                - get(key, default=None, /)
                - items() 
                - keys()
                - pop(key, /)
                - pop(key, default, /) : if key in dict return removed value else return default value
                - popitem() : remove and return a (key, value) pair 
                - reversed(d)
                    reversed(d.keys())
                - setdefault(key, default=None, /): if key in dict return value or default value
                - update(**kwargs)
                - update(mapping, /, **kwargs)
                - update(iterable, /, **kwargs)
                - values()
                - d | other : merges two dictionaries and value of other takes priority if same value
                - d =| other : merge and update
            - dictonary view objects: obj returned by dict.keys(), dict.values(), and dict.items()
                (view objects are dynamic and reflect dict changes)
                - can do set operations like &, ^ and |
                - len(dictview)
                - iter(dictview)
                - x in dictview
                - reversed(dictview)
                - dictview.mapping
    - enumerate(): return index position, value
    - zip(): pairs two lists 
    - reversed()
    - sorted()
    - sorted(set())
    - math.isnan()
    - More on conditions:
        - not has more priority than and, or
        - short circuit operators:
        - walrus operator
        - sequence comparison 
            - Compare element by element (lexicographical order).
            -  Nested sequences are compared recursively.
            -  Shorter sequences are considered smaller if elements match.
            -  Strings follow Unicode order.
            -  Numeric types are compared by value, but incompatible types raise TypeError.

- Modules
    - import fileName
    - from fileName import var1, func1
    - from fileName import *
    - from fileName import var1 as var22

    - func2 = fileName.func2 (to rename a function)
    - can be used to import global variables
    - not customary but import all at the beginning
    
    -- Executing modules as scripts
        - python fileName.py <arguments>
            - this executes with __name__ = "__main__"
            - if __name__ == "__main__":
                import sys
                fib(int(sys.argv[1]))
        - does not work for import fibo
        - module search path 
            - built-in modules
            - the directory of your script
            - the directories in PYTHONPATH
            - the standard library and site-packages
            - so don't use same fileName as standard library for your custom
                modules as it would override it.
            - compiler caching
                - python caches python modules as __pycache__ and checks if the 
                    file is the latest version of module
                - it only helps to save the module importing time not the Executing
                    time
                - only skips it if the script is runned from ide 
                     or if there is no source file 

    - sys.path
    - dir(): return all the names of var, mods, funs in your current file
    - dir(sys): returns all the names inside sys or module

    - Packages:
        - __init__.py file are required to make Python treat directories contaning the file as packages
        - __init__.py can be a empty file but can also execute initialization code or set the __all__ variables
        - __init__.py only initializes once
        - import sound.effects.echo (for this you must use the full name)
            sound.effects.echo.echofilter(input, output, delay=0.7, atten=4)

        - from scound.effects import echo
            echo.echofilter(input, output, delay=0.7, atten=4)
        
        - from sound.effects.echo import echofilter
            echofilter(input, ouuput, delay=0.7, atten=4)
        
        - note: from package import item, item can be submodule or function or var
            but import statement first checks whether the item is defined and checks if the item is 
            a package or module

        - Importing * from a package
            - we need __all__ inside the __init__.py file for package
            - __all__ can only have module 
            - for subpackages use this syntax:
                for . import math_utils, string_utils
                __all__ = ['math_utils', 'string_utils']
            - import of modules is required for subpackages as it will not do it automatically
            - be aware that submodule could be shadowed by locally defined names
            - if no __all__ is defined then the __init__ file will run and only the variables in it will be
                exported

        - without __all__ defined in module it will import all items in that module that doesnot start with _.
        
        - Intra-package References:
            - from . import echo (current directory)
            - from .. import formats (parent directory)
            - from ... import equalizer (grand-parent directory and so on)
            - from ..filter import equalizer


- Input and Output 
    - Fancier Output Formatting
        - formatted string liternal : begin a string with f or F and write expressions in { }
            f'Result of the {year} {event}'
            -- ':' after integer will cause that filed to be a minimum number of characters wide.
                f'{name:10} ==> {phone:10d}'
            -- '!a' : applies ascii()
            -- '!s' : applies str()
            -- '!r' : applies repr()
            -- 'variable=" : shows full expression
            
        - str.format() : 
            '{:-9} Yes votes {:2.2%}'.format(42_572_654, 95_705_149)
        - str slicing or concatenatation
    
    - Reading and Writing Files
        -  f = open("filename",'w', encoding="utf-8")
        - use "with" when dealing with file objects
            - with open(filename, encoding="utf-8") as f:
                read_data = f.read()
        - f.close()
        - methods of file objects
            - f.read(*size) : when size is omitted or negative the entire contents of the 
                file will be read and returned. And end of file will return a empty string ""
            - f.readline() : reads a single line from a file. "\n" is left at the end of string
                and only ommited for last line of the file.
                - if it returns a empty string means it has reached end of the file
            - f.readlines() or
                list(f) : returns all the lines of a file in a list 
            - f.write(string): writes contents of string to the file and returns num of char written 
            - f.writelines(): takes list and write content in the file
            - other types of objs need to be converted to string or byte obj before writing them:
            - f.tell() : returns am int giving the objs current position in file 
                            in byte for binary mode
                            in opaque number for text mode
            - f.seek(offset, whence) : to change the file obj's position 
                - offset: position in bytes
                - whence: where to start
                    - 0: beginning of file
                    - 1: current file position
                    - 2: end of file 
        - json:
            - json.dumps(value): converts json to string and return it
            - json.dump(value, f): converts json into string and writes it in a file object
            - json.loads(value): converts json string to json from string
            - json.load(value, f): converts json from file object 

- Errors and Exceptions
    - 
    try:
        pass
    except Error:
        pass
    - may have more than one except clause
    - except clause can include multiple exceptions as paranthesized tuple
        except (RuntimeError, TypeError, NameError):
            pass
    - Exceptions Class can be used to create subError classes
        class B(Exception):
            pass

        class C(B):
            pass

        class D(C):
            pass

        for cls in [B, C, D]:
            try: 
                raise cls()
            except D:
                print("D")
            except C:
                print("C")
            except B:
                print("B")
    
    - if Exception as inst:
        - value passed to exception is stored in inst.args
        - and print(inst) shows that instances value due to __str__()

            try:
                raise Exception("hero", "honda")
            except Exception as i:
                print(type(i))
                print(i.args)
                print(i)

                x, y = i.args
                print('x =', x)
                print('y = ', y)

    - BaseException is the common base class of all expections
    - One of its subclass is Exception, which is the base class for all non-fatal exception
    - 
        import sys

        try:
            f = open('myfile.txt')
            s = f.readline()
            i = int(s.strip())
        except OSError as err:
            print("OS error:", err)
        except ValueError:
            print("Could not convert data to an integer.")
        except Exception as err:
            print(f"Unexpected {err=}, {type(err)=}")
            raise
    - "else" clause run only if no exceptions were raised in try clause
    - it also handles expections raised inside a function

        def this_fails():
            x = 1/0

        try:
            this_fails()
        except ZeroDivisionError as err:
            print("Handling run-time error", err)

    - "raise": use to indicate the expection to be raised
        - raise ValueError
        - must be a exception instance or an exception class(a class derived from BaseException, such as Exception)
        - to not handle an expection use just raise again 
    
    - Exception Chaining: 
        - raise TypeError: this causes exception chaininng and may be hard to read
        - raise TypeError from Error: this make a relationship with the original error and makes it easier to read.
        - raise Error from None : disables automatic expection chaining

    - Defining Clean-up actions:
        - "finally" clause is used to execute last task of try statement before completion.
        
            -Exception in try → handled by except if matches, otherwise re-raised after finally.
            -Exception in except or else → re-raised after finally.
            -finally with break, continue, return → previous exceptions are ignored (discouraged).
            -try with break, continue, return → finally runs before the statement executes.
            -return in finally → overrides any return from try or except (discouraged).

    - Raising and Handling Multiple Unrealed Exceptions
        - For concurrency framework, use "ExceptionGroup"
        - 
            errList = [SystemError("wow error system"), TypeError("OOOh noo type error")]
            raise ExceptionGroup("Group exception here", errList)
    
    - Adding Exceptions with Notes
        - e.add_note("msg")
            raise

-Classes
    - all members are public and all functions are virtual
    - built-in types types can be used as base classes for extension for extension by the user.
    - like c++, most built-in operator like arthematic operators, sub-scription, etc. can be redefined for class instances.
    - Scopes: 
        1. Namespace

            Map of name → object.

            Types: built-in, module, function local, object attributes.

            Names in different namespaces don’t conflict.

        2. Attributes

            Anything after a dot (obj.x).

            Module attributes = module’s global names.

            Can assign/delete attributes.

        3. Namespace Lifetime

            Built-in: created when Python starts.

            Module: created when module runs.

            Function: created on call, deleted on return.

            Each function call has its own local namespace.

        4. Scope

            Region where a name is directly accessible.

            Determined by where code is written (textual).

        5. LEGB Rule (name search order)

            Local

            Enclosing

            Global

            Built-in

        6. Assignment Rules

            Assignment always creates a local name by default.

            del x removes name from local scope.

            import and def also bind names locally.

        7. global

            Forces a variable to be stored in global scope.

        8. nonlocal

            Used in nested functions.

            Refers to a variable in the nearest enclosing scope.

        9. Class Namespace

            Class definitions create a new namespace.

            Methods and variables inside belong to the class.

        10. Key Idea

            Namespace = where names live.

            Scope = rules for where Python looks for names.


        - Class Definitions:
            - syntax->    
                class ClassName: 
                    pass
            - classes can be defined in if or functions 
        
        - CLass Objects:
            - classes have two operations attribute references and instantiation.
            - __init__(self): to initial the state of the class
        
        - Instance Objects:
            - It has only attribute references and its valid attribute names are:
                data attributes and Methods
        - Method Objects:
            - can be stored for later use like.
                xf = x.F
            - so it links the class definition and the instance with this name
            - bound method: no need to pass self
        
        - don't use same mutable object in as a shared variable in a class
            - class Dog:
                tricks = []
            
            instead use
            
                class Dog:
                    def __init__(self,name):
                        self.name = name
                        self.tricks = []
                 
            - This variable will be used by every instances of the class rather than creating a new one.

        - you can assign function object to local variable in the class
            - def f1(self, x, y):
                return min(x, x+y)

            class C:
                f = f1
                def g(self):
                    return "hello world"
                h = g

        - method can call other methodss by using method attributes of self argument
        - class body is not a scope for methods but can access global scope 

        - Inheritance
            - class DerivedClassName(BaseClassName):
                pass
            
            - derived class may override methods of their base classes 
            - when overriding method to call base class you can use:
                - BaseClassName.methodname(self, arguments).
            
            - two built-in function for inheritance:
                - isinstance(obj, int)
                - issubclass(bool, int)

        - Multiple Inheritance
            - class DerivedClassName(Base1, Base2, Base3):
                pass
            
            - when python class seaches for methods or attribute in multiple inheritance:
                - goes from left to right of the base defined list
                - depth first approach 
                - never searchs the same class twice

            - when using super(), it uses dynamic linearization algorithm to prevent the diamond problem
        
        - Private Variables
            - Does not exists in python 
            - "_" underscore name prefix can be use to treat as non-public part of API
            - name mangling:
                - changes __spam to _classname__spam

            -eval, exe, getattr(), setattr() and delattr(), as well as when referencing __dict__ 
                doesnot wwork with mangling
        
        - dataclass: like a struct , helps to bundle data
            - syntax:
            from dataclasses import dataclass
            
            @dataclass
            class Employee:
                name: str
                dept: str
                salary: int

        - iterator  
            - behind the scenes, the for statement calls iter() on the container obj. 
                after that the func returns a iterator object
                which defines the method __next__() which accesses all one at a time
                when no more elements __next__() raises StopIteration exception, which stops the loop
                you can call the __next__() using next() built in function
            
            - for custom class iterator defined __iter__() and __next__(),
                __iter__() can just return self
                __next__() should return the value you want in the next iteration

                class Reverse:
                def __init__(self, data):
                    self.data = data
                    self.index = len(data)

                def __iter__(self):
                    return self

                def __next__(self):
                    if self.index == 0:
                        raise StopIteration
                    self.index = self.index - 1
                    return self.data[self.index-1]
                
        - generators
            - yield: gives one value and then pauses the function to resume it later
            - used with function
            - can also be done with class based iterator like defining __iter__() and __next__()
        
        - generator expression
            - like list comprehension but uses () and are memory friendly
            - useful for passing list comprehension into some function like sum, max, or set as it 
                saves memory
            - syntax:
                sum(i*i for i in range(10))
                unique_words = set(word for line in page for word in line.split())
                valedictorian = max((student.gpa, student,name) for student in graduates)
