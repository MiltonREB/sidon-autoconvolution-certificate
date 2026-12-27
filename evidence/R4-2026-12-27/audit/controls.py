"""Corruption controls on temporary copies only. Run after replay.py."""
from replay import base, rows, restore, replay, check_tables, Path, tempfile

def rejects(label, test):
    try:
        test()
    except AssertionError:
        print('Rejected', label)
    else:
        raise RuntimeError('Accepted invalid input: '+label)

if __name__=='__main__':
    kit=base.parent
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        check_tables(kit)
        source=(kit/'history.csv').read_text()
        value=rows['F17']['upper_18']
        assert source.count(value)==1
        (folder/'history.csv').write_text(source.replace(value,'1.5'))
        rejects('modified F17 bound',lambda:check_tables(folder))
        rows['Fprime']['peak']+=1
        try:
            rejects('modified Fprime peak',lambda:restore(folder,kit))
        finally:
            rows['Fprime']['peak']-=1
        restore(folder,kit)
        with (folder/'F').open('r+b') as f:
            bit=f.read(1)[0]^1
            f.seek(0)
            f.write(bytes([bit]))
        rejects('modified F height',lambda:replay(folder))
