import unittest

import numpy as np
from contrast_step import choose


class ContrastStepTest(unittest.TestCase):
    def test_alpha_zero_matches_greedy_and_index_tie(self):
        for i in range(50):
            p = np.random.default_rng(i).normal(size=128)
            f = np.random.default_rng(i+100).normal(size=128)
            self.assertEqual(choose(p, f, alpha=0).token, int(np.argmax(p)))
        self.assertEqual(choose([2., 2.,0.], [1.,1.,0.], alpha=0).token, 0)

    def test_foil_can_change_plausible_choice(self):
        r = choose([3., 2.8, 0.1], [3., 0., 0.1])
        self.assertEqual((r.token, r.plus_argmax), (1, 0))

    def test_anti_prior_cannot_force_implausible_token(self):
        r = choose([3., 2.8, -9.], [3., 4., -200.])
        self.assertNotEqual(r.token, 2)
        self.assertEqual(r.eligible_count, 2)

    def test_additive_logit_constants_invariant(self):
        p, f = np.array([3.,2.8,0.1]), np.array([3.,0.,0.1])
        self.assertEqual(choose(p, f), choose(p+100., f-200.))

    def test_full_positive_confidence_marks_only_tied_best(self):
        r = choose([0.,2.,2.], [0.,3.,1.], plausibility=1.)
        self.assertEqual((r.token,r.eligible_count), (2,2))

    def test_exact_contrast_tie_uses_lower_id(self):
        self.assertEqual(choose([2.,2.,1.], [2.,2.,1.]).token, 0)

    def test_nonfinite_or_misaligned_rejected(self):
        for p,f in [
            ([1.,2.],[1.]), ([1.,np.nan],[1.,2.]), ([1.,2.],[1.,np.inf]),
            ([[1.,2.]],[[1.,2.]]), ([],[]), ([1.],[1.]),
        ]:
            with self.subTest(p=p, f=f), self.assertRaises(ValueError):
                choose(p,f)

    def test_bad_control_value_rejected(self):
        for alpha,rho in ((-1,.05),(float('inf'),.05),(.25,0),(.25,1.1)):
            with self.subTest(alpha=alpha,rho=rho), self.assertRaises(ValueError):
                choose([1.,2.],[1.,2.],alpha=alpha,plausibility=rho)


if __name__ == '__main__':
    unittest.main()
