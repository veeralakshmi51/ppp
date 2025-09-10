def demo_args(*args,**kwargs):
    print("args:",args)
    print(type(args))
    print("kwargs:",kwargs)
    print(type(kwargs))
demo_args(1,2,3,"karthi",name="veera",age=25)
