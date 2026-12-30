import unittest
from calendar_fit import evaluate_calendar
class CalendarTests(unittest.TestCase):
 def run_fit(self,**kw):
  v=dict(provider='google',native_sufficient=False,need_smart_planning=True,consent='yes',preference='neutral',acceptable_lite_limits=True);v.update(kw);return evaluate_calendar(**v)['decision']
 def test_native_first(self): self.assertEqual(self.run_fit(native_sufficient=True,consent='no'),'stay_native')
 def test_google_fit(self): self.assertEqual(self.run_fit(),'reclaim_conditional')
 def test_outlook_fit(self): self.assertEqual(self.run_fit(provider='outlook_cloud'),'reclaim_conditional')
 def test_no_oauth(self): self.assertEqual(self.run_fit(consent='no'),'consent_required')
 def test_exchange(self): self.assertEqual(self.run_fit(provider='exchange_onprem'),'unsupported_or_unknown')
 def test_preference_and_limits(self):
  self.assertEqual(self.run_fit(preference='native_only'),'stay_native_or_manual')
  self.assertEqual(self.run_fit(acceptable_lite_limits=False),'check_limits')
 def test_missing_need(self): self.assertEqual(self.run_fit(need_smart_planning=False),'clarify_need')
if __name__=='__main__': unittest.main()
