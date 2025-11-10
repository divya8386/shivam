class TextEditor:
    def __init__(self):
        self.document=""
        self.undo_stack=[]
        self.redo_stack=[]
    def make_change(self,new_text):
        self.undo_stack.append(self.document)
        self.redo_stack.clear()
        self.document=new_text
        self.display()
    def undo(self):
        if not self.undo_stack:
            print("Nothing to undo")
            return    
        self.redo_stack.append(self.document)
        self.document=self.undo_stack.pop()
        self.display()    
    def redo(self):
        if not self.redo_stack:
            print("Nothing to redo")
            return    
        self.undo_stack.append(self.document)
        self.document=self.redo_stack.pop()
        self.display()
    def display(self):
        print(f"Document:'{self.document}'")
editor=TextEditor()
editor.make_change("Hello")
editor.make_change("Hello, World") 
editor.undo()
editor.redo()
editor.make_change("Hello,AI")
editor.undo()               