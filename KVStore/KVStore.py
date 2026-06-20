# ref- https://leetcode.com/discuss/post/279913/bloomberg-onsite-key-value-store-with-tr-kcrv/
# https://leetcode.com/discuss/post/7220995/first-online-working-code-of-transaction-p169/
import pytest

class KVStore:
    def __init__(self):
        self.store = {}
        # stack of dicts to handle nested transactions, top dict is the innermost txn     
        self.transactionStack = []

    
    def set(self, k, v):
        if self.transactionStack:
            self.transactionStack[-1][k] = v
            return
        self.store[k] = v

    def get(self, k):
        if self.transactionStack:
            for txn in reversed(self.transactionStack):
                if k in txn:
                    if txn[k] is None:
                        raise KeyError(f"No key found for: {k}")
                    return txn[k]
        if k in self.store:
            return self.store[k]
        raise KeyError(f"No key found for: {k}")
    
    def delete(self, k):
        if self.transactionStack:
            for txn in reversed(self.transactionStack):
                if k in txn:
                    self.transactionStack[-1][k]=None
                    return
            if k in self.store:
                self.transactionStack[-1][k]=None
                return
            raise KeyError(f"No key found for: {k}")
        # raises keyerror if not found. Else use self.store.pop(k,None)
        del self.store[k]
    
    def begin(self):
        self.transactionStack.append({})

    def commit(self):
        if not self.transactionStack:
            raise ValueError("Nothing to commit!")
        
        InnerMostTxnDict = self.transactionStack.pop()
        if self.transactionStack:
            # merge into parent. Don't persit to store yet
            self.transactionStack[-1].update(InnerMostTxnDict)
        else:
            for k in InnerMostTxnDict:
                if InnerMostTxnDict[k] is None:
                    self.store.pop(k)
                else:
                    self.store[k]=InnerMostTxnDict[k]
    
    def rollback(self):
        if not self.transactionStack:
            raise ValueError("Nothing to rollback!")
        self.transactionStack.pop()

def test_KVSTore():
    kv = KVStore()
    kv.set(1, "raj")
    kv.set(2, "boss")

    assert(kv.get(1)=="raj")
    assert(kv.get(2)=="boss")
    with pytest.raises(KeyError):
        kv.get(3)
    kv.delete(2)
    with pytest.raises(KeyError):
        kv.get(2)
    # kv.get(2) raises error

def test_KVSTore_with_transaction_support_simple_commit():
    kv = KVStore()
    kv.set(1, "raj")
    kv.begin()
    kv.set(2, "boss")
    assert(kv.get(1)=="raj")
    assert(kv.get(2)=="boss")
    kv.commit()
    assert(kv.get(1)=="raj")
    assert(kv.get(2)=="boss")

def test_KVSTore_with_transaction_support_with_rollback():
    kv = KVStore()
    kv.set(1, "raj")
    kv.begin()
    kv.set(2, "boss")
    assert(kv.get(2)=="boss")
    kv.rollback()
    with pytest.raises(KeyError):
        kv.get(2)
    assert(kv.get(1)=="raj")
    kv.begin()
    kv.set(2, "boss")
    kv.commit()
    assert(kv.get(2)=="boss")

test_KVSTore()
test_KVSTore_with_transaction_support_simple_commit()
test_KVSTore_with_transaction_support_with_rollback()
