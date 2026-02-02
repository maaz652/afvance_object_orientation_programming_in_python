class Employee:

    def __init__(self):
        print("employee created......")

    def __del__(self):
        print("destructor deleted......")

    def created_obj():
        print("making object......")
        obj = Employee()
        print("function end......")
        return obj
    
    print("calling create_obj function......")
    obj = created_obj()
    print("program end......")