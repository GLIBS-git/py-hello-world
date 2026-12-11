'''
    Template demo Glibs Python scripts
'''
#!/usr/bin/python3
import package_demo.glibs_base_tools as glibs_base_tools
import sys

def main(_args):
    menu()

def menu():
    glibs_base_tools.clear_console()    
    # Uncomment the test you want to run:
    test()

def test():
    print("==== Test ====")
    print(0 << 6)
    print(1 << 6)
    print(f"{(1 << 6):b}")
    print(2 << 6)
    print(f"{(2 << 6):b}")



def template():
    print("==== Test ====")

if __name__ == "__main__": # This will run if the script was run directly, not called as the module
    main(sys.argv)
    sys.exit() # Stops the script








