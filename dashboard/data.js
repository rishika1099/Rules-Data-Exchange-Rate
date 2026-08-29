window.EXCH = {
  "generated": "2026-08-29T05:27:05Z",
  "runtime_seconds": 67.4,
  "dataset": "20 Newsgroups, 4 topics, headers and quotes removed",
  "n_test": 1575,
  "seed_docs": 300,
  "seeds": [
    0,
    1,
    2,
    3,
    4
  ],
  "data_sizes": [
    20,
    40,
    80,
    160,
    320,
    640,
    1280,
    2000
  ],
  "rule_counts": [
    0,
    2,
    5,
    10,
    20
  ],
  "example_rules": [
    "graphics",
    "files",
    "file",
    "video",
    "gif",
    "postscript",
    "code",
    "windows",
    "format",
    "line",
    "bit",
    "card",
    "points",
    "cview",
    "algorithm",
    "problem",
    "thanks",
    "temp",
    "sphere",
    "curve",
    "car",
    "cars",
    "driving",
    "dealer"
  ],
  "grid": [
    {
      "rules_per_class": 0,
      "n_rules": 0,
      "alone_accuracy": null,
      "curve": [
        {
          "n": 20,
          "accuracy": 0.2596,
          "sd": 0.0162
        },
        {
          "n": 40,
          "accuracy": 0.3548,
          "sd": 0.0844
        },
        {
          "n": 80,
          "accuracy": 0.442,
          "sd": 0.1132
        },
        {
          "n": 160,
          "accuracy": 0.6842,
          "sd": 0.0373
        },
        {
          "n": 320,
          "accuracy": 0.7613,
          "sd": 0.0103
        },
        {
          "n": 640,
          "accuracy": 0.8189,
          "sd": 0.0158
        },
        {
          "n": 1280,
          "accuracy": 0.8466,
          "sd": 0.0026
        },
        {
          "n": 2000,
          "accuracy": 0.8625,
          "sd": 0.003
        }
      ]
    },
    {
      "rules_per_class": 2,
      "n_rules": 8,
      "alone_accuracy": 0.44952380952380955,
      "curve": [
        {
          "n": 20,
          "accuracy": 0.3834,
          "sd": 0.0409
        },
        {
          "n": 40,
          "accuracy": 0.5064,
          "sd": 0.0564
        },
        {
          "n": 80,
          "accuracy": 0.5305,
          "sd": 0.0312
        },
        {
          "n": 160,
          "accuracy": 0.5912,
          "sd": 0.04
        },
        {
          "n": 320,
          "accuracy": 0.6371,
          "sd": 0.0185
        },
        {
          "n": 640,
          "accuracy": 0.731,
          "sd": 0.0159
        },
        {
          "n": 1280,
          "accuracy": 0.8022,
          "sd": 0.0066
        },
        {
          "n": 2000,
          "accuracy": 0.8292,
          "sd": 0.0016
        }
      ]
    },
    {
      "rules_per_class": 5,
      "n_rules": 20,
      "alone_accuracy": 0.518095238095238,
      "curve": [
        {
          "n": 20,
          "accuracy": 0.4236,
          "sd": 0.0449
        },
        {
          "n": 40,
          "accuracy": 0.5091,
          "sd": 0.0488
        },
        {
          "n": 80,
          "accuracy": 0.5667,
          "sd": 0.02
        },
        {
          "n": 160,
          "accuracy": 0.638,
          "sd": 0.0283
        },
        {
          "n": 320,
          "accuracy": 0.6754,
          "sd": 0.0187
        },
        {
          "n": 640,
          "accuracy": 0.7263,
          "sd": 0.0144
        },
        {
          "n": 1280,
          "accuracy": 0.7876,
          "sd": 0.0113
        },
        {
          "n": 2000,
          "accuracy": 0.8194,
          "sd": 0.003
        }
      ]
    },
    {
      "rules_per_class": 10,
      "n_rules": 40,
      "alone_accuracy": 0.5714285714285714,
      "curve": [
        {
          "n": 20,
          "accuracy": 0.4467,
          "sd": 0.0286
        },
        {
          "n": 40,
          "accuracy": 0.4935,
          "sd": 0.0404
        },
        {
          "n": 80,
          "accuracy": 0.5884,
          "sd": 0.0269
        },
        {
          "n": 160,
          "accuracy": 0.6185,
          "sd": 0.0293
        },
        {
          "n": 320,
          "accuracy": 0.6717,
          "sd": 0.0222
        },
        {
          "n": 640,
          "accuracy": 0.7305,
          "sd": 0.0133
        },
        {
          "n": 1280,
          "accuracy": 0.7912,
          "sd": 0.0077
        },
        {
          "n": 2000,
          "accuracy": 0.8229,
          "sd": 0.0022
        }
      ]
    },
    {
      "rules_per_class": 20,
      "n_rules": 80,
      "alone_accuracy": 0.6006349206349206,
      "curve": [
        {
          "n": 20,
          "accuracy": 0.4142,
          "sd": 0.0376
        },
        {
          "n": 40,
          "accuracy": 0.4583,
          "sd": 0.0205
        },
        {
          "n": 80,
          "accuracy": 0.5825,
          "sd": 0.0455
        },
        {
          "n": 160,
          "accuracy": 0.6462,
          "sd": 0.0113
        },
        {
          "n": 320,
          "accuracy": 0.6646,
          "sd": 0.0035
        },
        {
          "n": 640,
          "accuracy": 0.734,
          "sd": 0.0066
        },
        {
          "n": 1280,
          "accuracy": 0.7721,
          "sd": 0.006
        },
        {
          "n": 2000,
          "accuracy": 0.7995,
          "sd": 0.0027
        }
      ]
    }
  ],
  "exchange": [
    {
      "target": 0.55,
      "baseline_examples": 108.97403091543552,
      "per_rule": {
        "8": {
          "examples_needed": 100.0,
          "examples_saved": 9.0,
          "per_rule_worth": 1.13
        },
        "20": {
          "examples_needed": 65.4,
          "examples_saved": 43.5,
          "per_rule_worth": 2.18
        },
        "40": {
          "examples_needed": 60.4,
          "examples_saved": 48.5,
          "per_rule_worth": 1.21
        },
        "80": {
          "examples_needed": 66.7,
          "examples_saved": 42.2,
          "per_rule_worth": 0.53
        }
      }
    },
    {
      "target": 0.65,
      "baseline_examples": 145.0817738703652,
      "per_rule": {
        "8": {
          "examples_needed": 352.0,
          "examples_saved": -206.9,
          "per_rule_worth": -25.86
        },
        "20": {
          "examples_needed": 199.9,
          "examples_saved": -54.8,
          "per_rule_worth": -2.74
        },
        "40": {
          "examples_needed": 241.2,
          "examples_saved": -96.1,
          "per_rule_worth": -2.4
        },
        "80": {
          "examples_needed": 184.6,
          "examples_saved": -39.5,
          "per_rule_worth": -0.49
        }
      }
    },
    {
      "target": 0.75,
      "baseline_examples": 289.08805526378666,
      "per_rule": {
        "8": {
          "examples_needed": 770.0,
          "examples_saved": -480.9,
          "per_rule_worth": -60.12
        },
        "20": {
          "examples_needed": 836.7,
          "examples_saved": -547.6,
          "per_rule_worth": -27.38
        },
        "40": {
          "examples_needed": 799.6,
          "examples_saved": -510.5,
          "per_rule_worth": -12.76
        },
        "80": {
          "examples_needed": 856.2,
          "examples_saved": -567.2,
          "per_rule_worth": -7.09
        }
      }
    },
    {
      "target": 0.8,
      "baseline_examples": 509.80548842952595,
      "per_rule": {
        "8": {
          "examples_needed": 1252.9,
          "examples_saved": -743.1,
          "per_rule_worth": -92.88
        },
        "20": {
          "examples_needed": 1523.3,
          "examples_saved": -1013.5,
          "per_rule_worth": -50.68
        },
        "40": {
          "examples_needed": 1448.8,
          "examples_saved": -939.0,
          "per_rule_worth": -23.48
        },
        "80": null
      }
    }
  ],
  "crossovers": [
    {
      "n_rules": 8,
      "n_examples": 160,
      "with": 0.5912,
      "without": 0.6842
    },
    {
      "n_rules": 20,
      "n_examples": 160,
      "with": 0.638,
      "without": 0.6842
    },
    {
      "n_rules": 40,
      "n_examples": 160,
      "with": 0.6185,
      "without": 0.6842
    },
    {
      "n_rules": 80,
      "n_examples": 160,
      "with": 0.6462,
      "without": 0.6842
    }
  ]
};
