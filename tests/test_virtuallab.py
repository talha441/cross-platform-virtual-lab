import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from virtuallab import route
class T(unittest.TestCase):
 def test_android_pc(self):self.assertEqual(route('windows-pc','android')['possible'],'Yes')
 def test_ios_pc(self):self.assertEqual(route('windows-pc','ios')['possible'],'No')
 def test_mac_windows(self):self.assertEqual(route('mac','windows')['possible'],'Yes')
if __name__=='__main__':unittest.main()
