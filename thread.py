import threading
def print_cube(num):
print("cube:{}".format(num*num*num*))
def print_square(num):
print("square:{}".format(num*num*))
if_name_=="_main_".
t1=threading,thread(+(target=print_sqayre,args=(10))
t=threading,thread(target=print_cube,args(10))
t1.start()
t2.start()
t1.join()
t2.join()
print("done")