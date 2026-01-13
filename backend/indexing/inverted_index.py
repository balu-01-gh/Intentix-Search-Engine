from collections import defaultdict
from indexing.tokenizer import tokenize

class InvertedIndex:
    def __init__(self):
        self.index=defaultdict(dict)
        self.doc_lengths={}
        self.documents={}
        
    def add_document(self, doc_id:int, text:str):
        tokens=tokenize(text)
        self.doc_lengths[doc_id]=len(tokens)
        
        for token in tokens:
            self.index[token][doc_id]=self.index[token].get(doc_id,0)+1
            
    def build(self, docs:list[dict]):
        for doc in docs:
            self.documents[doc['id']]=doc
            self.add_document(doc['id'], doc['content'])