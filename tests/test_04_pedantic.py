"""
Test cases for PdgParticle.
"""
from __future__ import print_function

import unittest

import pdg
from pdg.errors import PdgAmbiguousValueError, PdgNoDataError


class TestData(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.api = pdg.connect(pedantic=True)

    def test_properties(self):
        self.assertRaises(PdgAmbiguousValueError, getattr, self.api.get('M012')[0], 'mass')

    def test_summary(self):
        self.assertRaises(PdgAmbiguousValueError, self.api.get('S013D').best_summary)

    def test_unstable_hadron_lifetimes_pedantic(self):
        mcids_with_width_limit = [9000221, 9010221, 9000111, 20113, 100111, 10221, 423, 433, 10431, 20433]
        mcids_no_width = [9000113, 513, 533]
        for mcid in mcids_with_width_limit:
            p = self.api.get_particle_by_mcid(mcid)
            self.assertRaises(PdgNoDataError, lambda: p.lifetime)
            self.assertIsNone(p.width)
            self.assertTrue(next(p.widths()).is_limit)
        for mcid in mcids_no_width:
            p = self.api.get_particle_by_mcid(mcid)
            self.assertRaises(PdgNoDataError, lambda: p.lifetime)
            self.assertRaises(PdgNoDataError, lambda: p.width)
