"""Automated human oversight and prediction traceability tests."""
from datetime import datetime
from pathlib import Path
import sys

import joblib
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import predict
from data_utils import load_raw


@pytest.fixture(scope='module')
def inputs():
    artifact = joblib.load(ROOT / 'models/rul_model_v0.1.0.joblib')
    train = load_raw(str(ROOT / 'data/raw/train_FD001.txt'))
    test = load_raw(str(ROOT / 'data/raw/test_FD001.txt'))
    previous_ranges = predict.RANGES.copy()
    predict.build_ranges(train)
    try:
        yield artifact, test
    finally:
        predict.RANGES.clear()
        predict.RANGES.update(previous_ranges)


@pytest.fixture
def result(inputs):
    artifact, test = inputs
    return predict.score_engine(test[test.unit == 1], artifact)


def test_human_review_status(result):
    assert result['status'] == 'SCORED'
    assert result['review_status'] == 'PENDING_HUMAN_REVIEW'


def test_advisory_notice(result):
    notice = result['notice'].lower()
    assert 'advisory' in notice
    assert 'qualified human review' in notice
    assert 'not a service interval' in notice
    assert 'simulated' in notice


def test_model_version(result):
    assert result['model_version'] == 'v0.1.0'


def test_prediction_timestamp(result):
    assert datetime.fromisoformat(result['timestamp']) <= datetime.now()


def test_invalid_input_has_no_prediction(inputs):
    artifact, test = inputs
    result = predict.score_engine(test[test.unit == 1].head(10), artifact)
    assert result['status'] == 'REJECTED'
    assert result['reasons']
    assert 'estimated_RUL_cycles' not in result
    assert 'review_status' not in result


def test_rul_limits(result, inputs):
    artifact, _ = inputs
    assert 0 <= result['estimated_RUL_cycles'] <= artifact['rul_cap']


def test_multiple_engines_require_review(inputs):
    artifact, test = inputs
    for unit, history in test.groupby('unit'):
        result = predict.score_engine(history, artifact)
        assert result['status'] == 'SCORED', f'Engine {unit}: {result}'
        assert result['unit'] == unit
        assert result['review_status'] == 'PENDING_HUMAN_REVIEW'

