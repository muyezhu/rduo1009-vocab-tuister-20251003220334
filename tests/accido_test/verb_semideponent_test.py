import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import pytest
from src.core.accido.endings import Verb
from src.core.accido.exceptions import InvalidInputError
from src.core.accido.misc import Case, EndingComponents, Gender, Mood, MultipleMeanings, Number, Tense, Voice
from src.utils import compare


class TestSemiDeponentVerbs:
    """Test cases for semi-deponent verbs."""
    
    def test_semideponent_basic(self):
        """Test basic semi-deponent verb creation."""
        word = Verb("audeo", "audere", "ausus sum", meaning="dare")
        assert word.semi_deponent is True
        assert word.deponent is False
        assert word.ppp == "ausus"
        assert word._ppp_stem == "aus"
        
    def test_semideponent_soleo(self):
        """Test soleo and derivatives which are semi-deponent and have no future."""
        word = Verb("soleo", "solere", "solitus sum", meaning="be accustomed")
        assert word.semi_deponent is True
        assert word.no_future is True
        
    def test_semideponent_invalid_ppp(self):
        """Test that providing a ppp argument raises an error for semi-deponent verbs."""
        with pytest.raises(InvalidInputError) as error:
            Verb("audeo", "audere", "ausus sum", "ausus", meaning="dare")
        assert str(error.value) == "Verb 'audeo' is semi-deponent, but ppp provided."
        
    def test_semideponent_missing_infinitive(self):
        """Test that missing infinitive raises an error for semi-deponent verbs."""
        with pytest.raises(InvalidInputError) as error:
            Verb("audeo", perfect="ausus sum", meaning="dare")
        assert str(error.value) == "Verb 'audeo' is not irregular, but no infinitive provided."
        
    def test_semideponent_repr(self):
        """Test __repr__ for semi-deponent verbs."""
        word = Verb("audeo", "audere", "ausus sum", meaning="dare")
        assert repr(word) == "Verb(audeo, audere, ausus sum, meaning=dare)"
        
    def test_semideponent_str(self):
        """Test __str__ for semi-deponent verbs."""
        word = Verb("audeo", "audere", "ausus sum", meaning="dare")
        assert str(word) == "dare: audeo, audere, ausus sum"
        
    def test_semideponent_voice(self):
        """Test that semi-deponent verbs have correct voice marking."""
        word = Verb("audeo", "audere", "ausus sum", meaning="dare")
        # Check present tense has semi-deponent voice
        present_key = "Vpresdpindsg1"
        assert present_key in word.endings
        # Check that active perfect forms don't exist
        active_perfect_key = "Vperactindsg1"
        assert active_perfect_key not in word.endings
        
    def test_semideponent_present_forms(self):
        """Test present tense forms for semi-deponent verbs."""
        word = Verb("audeo", "audere", "ausus sum", meaning="dare")
        # Present indicative first person singular
        assert word.get(tense=Tense.PRESENT, voice=Voice.SEMI_DEPONENT, mood=Mood.INDICATIVE, person=1, number=Number.SINGULAR) == "audeo"
        
    def test_semideponent_perfect_forms(self):
        """Test perfect tense forms for semi-deponent verbs."""
        word = Verb("audeo", "audere", "ausus sum", meaning="dare")
        # Perfect indicative first person singular (uses passive/deponent form)
        assert word.get(tense=Tense.PERFECT, voice=Voice.SEMI_DEPONENT, mood=Mood.INDICATIVE, person=1, number=Number.SINGULAR) == "ausus sum"
        
    def test_semideponent_add(self):
        """Test adding two semi-deponent verbs with same principal parts."""
        word1 = Verb("audeo", "audere", "ausus sum", meaning="dare")
        word2 = Verb("audeo", "audere", "ausus sum", meaning="venture")
        result = word1 + word2
        assert result == Verb("audeo", "audere", "ausus sum", meaning=MultipleMeanings(("dare", "venture")))
        
    def test_semideponent_conjugation_detection(self):
        """Test conjugation detection for semi-deponent verbs."""
        # Second conjugation semi-deponent
        word = Verb("audeo", "audere", "ausus sum", meaning="dare")
        assert word.conjugation == 2
        
        # First conjugation semi-deponent (theoretical example)
        # Most semi-deponents are 2nd conjugation, but test the logic
        word2 = Verb("gaudeo", "gaudere", "gavisus sum", meaning="rejoice")
        assert word2.conjugation == 2