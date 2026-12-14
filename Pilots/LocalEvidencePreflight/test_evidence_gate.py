import unittest
from dataclasses import replace
from evidence_gate import Evidence, prepare
S=Evidence("e1","a"*40,"task",True,"confirmed","Synthetic test note.")
class GateTests(unittest.TestCase):
    def lookup(self,*rs):
        return {(r.source_id,r.revision) for r in rs}
    def test_filters_by_scope_recency_and_exact_read_permission(self):
        old=replace(S,source_id="e2",current=False)
        other=replace(S,source_id="e3",task_id="other")
        secret=replace(S,source_id="e4")
        p=prepare("task",[S,old,other,secret],self.lookup(S,old,other))
        self.assertEqual(p.sources,(S,))
        self.assertEqual(p.mode,"model-review")
    def test_old_permission_does_not_allow_new_revision(self):
        self.assertEqual(prepare("task",[replace(S,revision="b"*40)],self.lookup(S)).mode,"defer")
    def test_missing_or_conflicting_evidence_defers(self):
        other=replace(S,source_id="e2",kind="awaiting")
        for records in [[],[S,other],[replace(S,kind="uncertain")]]:
            self.assertEqual(prepare("task",records,self.lookup(*records)).mode,"defer")
    def test_duplicate_id_with_different_current_revision_defers(self):
        other=replace(S,revision="b"*40)
        p=prepare("task",[other,S],self.lookup(other,S))
        self.assertEqual(p.sources,())
        self.assertEqual(p.mode,"defer")
    def test_oversize_defers_instead_of_truncating_evidence(self):
        big=replace(S,excerpt="ş"*2500)
        self.assertEqual(prepare("task",[big],self.lookup(big)).mode,"defer")
    def test_order_is_stable_and_exact_duplicate_collapses(self):
        other=replace(S,source_id="e2")
        self.assertEqual(prepare("task",[other,S,S],self.lookup(S,other)).sources,(S,other))
