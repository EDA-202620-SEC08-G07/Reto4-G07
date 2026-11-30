from DataStructures.List import single_linked_list as st

def new_queue():
    new = st.new_list()
    return new 

def enqueue (my_queue, element):
    st.add_last(my_queue, element)
    return my_queue

def dequeue(my_queue):
    if is_empty(my_queue):
        raise Exception('EmptyStructureError: queue is empty')
    element = st.remove_first(my_queue)
    return element
    
    
def is_empty(my_queue):
    if my_queue["size"] == 0:
        return True
    else: 
        return False  
    
    
def peek(my_queue):
    if st.is_empty(my_queue):
        raise Exception('EmptyStructureError: queue is empty')
    else:
        return st.get_element(my_queue,0)
    
def size(my_queue):
    return st.size(my_queue)