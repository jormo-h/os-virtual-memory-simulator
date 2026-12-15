import pytest

from modules.belady_anomaly import (
    analyze_frames,
    validate_inputs
)


# A temporary simulator for testing our analysis module.
def mock_simulator(reference_string, frame_count, algorithm):

    fault_counts = {
        3: 9,
        4: 10,
        5: 8
    }

    simulated_faults = fault_counts.get(frame_count, 5)

    return {
        "faults": min(simulated_faults, len(reference_string))
    }


def test_belady_anomaly_detected():

    references = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]

    result = analyze_frames(
        references,
        [3, 4],
        "FIFO",
        mock_simulator
    )

    assert result["anomaly_detected"] is True
    assert result["results"][0]["faults"] == 9
    assert result["results"][1]["faults"] == 10


def test_hits_calculation():

    references = [1, 2, 3, 1, 2]

    result = analyze_frames(
        references,
        [3],
        "FIFO",
        mock_simulator
    )

    assert result["results"][0]["hits"] == 0


def test_fault_rate_calculation():

    references = [1, 2, 3, 1, 2]

    result = analyze_frames(
        references,
        [3],
        "FIFO",
        mock_simulator
    )

    assert result["results"][0]["fault_rate"] == 100


def test_empty_reference_string():

    result = analyze_frames(
        [],
        [3],
        "FIFO",
        mock_simulator
    )
    assert result["results"][0]["faults"] == 0
    assert result["results"][0]["hits"] == 0
    assert result["results"][0]["fault_rate"] == 0

def test_invalid_frame_count():

    with pytest.raises(ValueError):

        analyze_frames(
            [1, 2, 3],
            [0],
            "FIFO",
            mock_simulator
        )


def test_invalid_reference_string():

    with pytest.raises(TypeError):

        analyze_frames(
            "1,2,3",
            [3],
            "FIFO",
            mock_simulator
        )