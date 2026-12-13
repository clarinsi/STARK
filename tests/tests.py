import csv
import filecmp
import os
import random
import shutil

import pytest
import stark
from stark.stark import read_settings, parse_args
from tests import *


def test_base():
    """
    Testing regular run.
    :return:
    """
    random.seed(12)
    if not os.path.exists(OUTPUT_DIR):
        os.mkdir(OUTPUT_DIR)
    config_file = os.path.join(CONFIGS_DIR, 'config_base.ini')
    settings = read_settings(config_file, parse_args([]))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_base.tsv'), os.path.join(CORRECT_OUTPUT_DIR, 'out_base.tsv'))


def test_greedy_complete():
    """
    Testing regular run.
    :return:
    """
    random.seed(12)
    if not os.path.exists(OUTPUT_DIR):
        os.mkdir(OUTPUT_DIR)
    config_file = os.path.join(CONFIGS_DIR, 'config_greedy_complete.ini')
    settings = read_settings(config_file, parse_args([]))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_greedy_complete.tsv'), os.path.join(CORRECT_OUTPUT_DIR, 'out_greedy_complete.tsv'))


def test_compare():
    """
    Test compare.
    :return:
    """
    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_compare.ini')
    settings = read_settings(config_file, parse_args([]))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_compare.tsv'), os.path.join(CORRECT_OUTPUT_DIR, 'out_compare.tsv'))
    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_compare.ini')
    settings = read_settings(config_file, parse_args(['--greedy_counter', 'yes']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_compare.tsv'), os.path.join(CORRECT_OUTPUT_DIR, 'out_compare.tsv'))


def test_query():
    """
    Test complete=no and query.
    :return:
    """
    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_query.ini')
    settings = read_settings(config_file, parse_args([]))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_query.tsv'), os.path.join(CORRECT_OUTPUT_DIR, 'out_query.tsv'))

    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_query.ini')
    settings = read_settings(config_file, parse_args(['--greedy_counter', 'yes']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_query.tsv'), os.path.join(CORRECT_OUTPUT_DIR, 'out_query.tsv'))


def test_fixed():
    """
    Test complete=no and query.
    :return:
    """
    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_base.ini')
    settings = read_settings(config_file, parse_args(['--fixed', 'no',
                                                      '--output', 'test_data/output/out_fixed.tsv']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_fixed.tsv'), os.path.join(CORRECT_OUTPUT_DIR, 'out_fixed.tsv'))

    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_base.ini')
    settings = read_settings(config_file, parse_args(['--greedy_counter', 'yes',
                                                      '--fixed', 'no',
                                                      '--output', 'test_data/output/out_fixed.tsv']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_fixed.tsv'), os.path.join(CORRECT_OUTPUT_DIR, 'out_fixed.tsv'))


def test_dir():
    """
    Test complete=no and query.
    :return:
    """
    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_base.ini')
    settings = read_settings(config_file, parse_args(['--input', 'test_data/input/dir_input/',
                                                      '--output', 'test_data/output/out_dir.tsv']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_dir.tsv'), os.path.join(CORRECT_OUTPUT_DIR, 'out_dir.tsv'))
    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_base.ini')
    settings = read_settings(config_file, parse_args(['--input', 'test_data/input/dir_input/',
                                                      '--output', 'test_data/output/out_dir.tsv',
                                                      '--greedy_counter', 'yes']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_dir.tsv'), os.path.join(CORRECT_OUTPUT_DIR, 'out_dir.tsv'))


def test_internal_storage():
    """
    Test internal storage.
    :return:
    """
    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_internal_storage.ini')
    output_mapper_dir = 'test_data/output/internal_saves'
    if os.path.exists(output_mapper_dir):
        shutil.rmtree(output_mapper_dir)
    settings = read_settings(config_file, parse_args([]))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_dir.tsv'), os.path.join(CORRECT_OUTPUT_DIR, 'out_dir.tsv'))

    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_internal_storage.ini')
    output_mapper_dir = 'test_data/output/internal_saves'
    if os.path.exists(output_mapper_dir):
        shutil.rmtree(output_mapper_dir)
    settings = read_settings(config_file, parse_args(['--greedy_counter', 'yes']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_dir.tsv'), os.path.join(CORRECT_OUTPUT_DIR, 'out_dir.tsv'))


def test_internal_storage2():
    """
    Test internal storage.
    :return:
    """
    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_base.ini')
    output_mapper_dir = 'test_data/output/internal_saves'
    if os.path.exists(output_mapper_dir):
        shutil.rmtree(output_mapper_dir)
    settings = read_settings(config_file, parse_args(['--internal_saves', 'test_data/output/internal_saves',
                                                      '--output', 'test_data/output/out_internal_storage2.tsv']))
    stark.run(settings)
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_internal_storage2.tsv'), os.path.join(CORRECT_OUTPUT_DIR,
                                                                                           'out_internal_storage2.tsv'))

    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_base.ini')
    output_mapper_dir = 'test_data/output/internal_saves'
    if os.path.exists(output_mapper_dir):
        shutil.rmtree(output_mapper_dir)
    settings = read_settings(config_file, parse_args(['--internal_saves', 'test_data/output/internal_saves',
                                                      '--output', 'test_data/output/out_internal_storage2.tsv',
                                                      '--greedy_counter', 'yes']))
    stark.run(settings)
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_internal_storage2.tsv'), os.path.join(CORRECT_OUTPUT_DIR,
                                                                                           'out_internal_storage2.tsv'))


def test_complexity():
    """
    Test complexity_measures: MDD-mean/MDD-structure/Max depth are always computed,
    NDD-mean/NDD-structure/N clauses/N T-units fall back to 'n/a' unless the matched
    subtree's root is the sentence root (deprel == 'root').
    :return:
    """
    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_complexity.ini')
    settings = read_settings(config_file, parse_args(['--detailed_results_file',
                                                       'test_data/output/detailed_results_file_complexity.tsv']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_complexity.tsv'), os.path.join(CORRECT_OUTPUT_DIR,
                                                                                     'out_complexity.tsv'))
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'detailed_results_file_complexity.tsv'),
                       os.path.join(CORRECT_OUTPUT_DIR, 'detailed_results_file_complexity.tsv'))

    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_complexity.ini')
    settings = read_settings(config_file, parse_args(['--detailed_results_file',
                                                       'test_data/output/detailed_results_file_complexity_greedy.tsv',
                                                       '--greedy_counter', 'yes']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_complexity.tsv'), os.path.join(CORRECT_OUTPUT_DIR,
                                                                                     'out_complexity.tsv'))
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'detailed_results_file_complexity_greedy.tsv'),
                       os.path.join(CORRECT_OUTPUT_DIR, 'detailed_results_file_complexity_greedy.tsv'))


def test_complexity_extended():
    """
    Test complexity_measures = extended: same root-gating as test_complexity, but with
    the full 8-column output (Max depth, MDD, MDD-mean, NDD, NDD-mean, N clauses, N T-units,
    Clauses/T-unit) instead of the 3-column 'yes' output.
    :return:
    """
    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_complexity_extended.ini')
    settings = read_settings(config_file, parse_args(['--detailed_results_file',
                                                       'test_data/output/detailed_results_file_complexity_extended.tsv']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_complexity_extended.tsv'), os.path.join(CORRECT_OUTPUT_DIR,
                                                                                              'out_complexity_extended.tsv'))
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'detailed_results_file_complexity_extended.tsv'),
                       os.path.join(CORRECT_OUTPUT_DIR, 'detailed_results_file_complexity_extended.tsv'))

    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_complexity_extended.ini')
    settings = read_settings(config_file, parse_args(['--detailed_results_file',
                                                       'test_data/output/detailed_results_file_complexity_extended_greedy.tsv',
                                                       '--greedy_counter', 'yes']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_complexity_extended.tsv'), os.path.join(CORRECT_OUTPUT_DIR,
                                                                                              'out_complexity_extended.tsv'))
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'detailed_results_file_complexity_extended_greedy.tsv'),
                       os.path.join(CORRECT_OUTPUT_DIR, 'detailed_results_file_complexity_extended_greedy.tsv'))


def test_output_settings():
    """
    Test complete=no and query.
    :return:
    """
    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_output_settings.ini')
    settings = read_settings(config_file, parse_args(['--detailed_results_file', 'test_data/output/detailed_results_file_query.tsv']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_output_settings.tsv'), os.path.join(CORRECT_OUTPUT_DIR,
                                                                                         'out_output_settings.tsv'))
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'detailed_results_file_query.tsv'), os.path.join(CORRECT_OUTPUT_DIR,
                                                                                           'detailed_results_file_query.tsv'))
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'sentence_count_file.tsv'), os.path.join(CORRECT_OUTPUT_DIR,
                                                                                         'sentence_count_file.tsv'))

    random.seed(12)
    config_file = os.path.join(CONFIGS_DIR, 'config_output_settings.ini')
    settings = read_settings(config_file, parse_args(['--detailed_results_file',
                                                      'test_data/output/detailed_results_file_greedy.tsv',
                                                      '--sentence_count_file',
                                                      'test_data/output/sentence_count_file_greedy.tsv',
                                                      '--greedy_counter', 'yes']))
    stark.run(settings)
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_output_settings.tsv'), os.path.join(CORRECT_OUTPUT_DIR,
                                                                                         'out_output_settings.tsv'))
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'detailed_results_file_greedy.tsv'), os.path.join(CORRECT_OUTPUT_DIR,
                                                                                           'detailed_results_file_greedy.tsv'))
    assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'sentence_count_file_greedy.tsv'), os.path.join(CORRECT_OUTPUT_DIR,
                                                                                         'sentence_count_file_greedy.tsv'))


def test_multi_value_feats():
    """
    Test multi-value features (e.g. PronType=Dem,Rel): values are kept whole and filters match any of them.
    :return:
    """
    for greedy_counter in ['no', 'yes']:
        random.seed(12)
        config_file = os.path.join(CONFIGS_DIR, 'config_multi_value_feats.ini')
        settings = read_settings(config_file, parse_args(['--greedy_counter', greedy_counter]))
        stark.run(settings)
        assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_multi_value_feats.tsv'),
                           os.path.join(CORRECT_OUTPUT_DIR, 'out_multi_value_feats.tsv'))

        # query with multiple features in one node and multi-value feature match
        random.seed(12)
        config_file = os.path.join(CONFIGS_DIR, 'config_multi_value_feats_query.ini')
        settings = read_settings(config_file, parse_args(['--greedy_counter', greedy_counter]))
        stark.run(settings)
        assert filecmp.cmp(os.path.join(OUTPUT_DIR, 'out_multi_value_feats_query.tsv'),
                           os.path.join(CORRECT_OUTPUT_DIR, 'out_multi_value_feats_query.tsv'))


def _run_depth_limit(*args):
    """
    Runs depth_limit config with given arguments and returns a dictionary of output rows, keyed by tree.
    """
    config_file = os.path.join(CONFIGS_DIR, 'config_depth_limit.ini')
    stark.run(read_settings(config_file, parse_args(list(args))))
    with open(os.path.join(OUTPUT_DIR, 'out_depth_limit.tsv'), encoding='utf-8', newline='') as f:
        return {row['Tree']: row for row in csv.DictReader(f, delimiter='\t')}


@pytest.mark.parametrize('greedy_counter', ['no', 'yes'])
def test_depth_limit(greedy_counter):
    """
    Test depth_limit with complete=yes: every token is a head of one tree, which is cut at the given depth.
    :return:
    """
    leaves = {'Marija', 'se', 'z', 'neverjetno', '.'}
    expected = {
        '0': leaves | {'sladka', 'torto', 'dobro'},
        '1': leaves | {'Marija < se < sladka > torto > .', 'z < dobro < torto', 'neverjetno < dobro'},
        '2': leaves | {'Marija < se < sladka > (z < dobro < torto) > .', 'z < (neverjetno < dobro) < torto',
                       'neverjetno < dobro'},
        '3': leaves | {'Marija < se < sladka > (z < (neverjetno < dobro) < torto) > .',
                       'z < (neverjetno < dobro) < torto', 'neverjetno < dobro'},
    }
    for depth_limit, trees in expected.items():
        rows = _run_depth_limit('--greedy_counter', greedy_counter, '--depth_limit', depth_limit)
        assert set(rows) == trees
        assert all(row['Absolute frequency'] == '1' for row in rows.values())

    # only nodes above the limit are guaranteed to have no further children
    rows = _run_depth_limit('--greedy_counter', greedy_counter, '--depth_limit', '1')
    assert rows['z < dobro < torto']['Grew-match query'].count('without') == 1

    # a disallowed label below the limit does not discard the tree
    rows = _run_depth_limit('--greedy_counter', greedy_counter, '--depth_limit', '1',
                            '--allowed_labels', 'nsubj|expl|obl|punct|root')
    assert 'Marija < se < sladka > torto > .' in rows

    with pytest.raises(ValueError):
        _run_depth_limit('--greedy_counter', greedy_counter, '--depth_limit', '1', '--query', '_ > (_ > _)')


@pytest.mark.parametrize('complete', ['yes', 'no'])
@pytest.mark.parametrize('depth_limit', ['0', '1', '2'])
def test_depth_limit_counters_match(complete, depth_limit):
    """
    Test that both counters return the same trees and that large depth_limit equals to unlimited depth.
    :return:
    """
    args = ['--input', 'test_data/input/multi_value_feats.conllu', '--node_type', 'upos', '--labeled', 'yes',
            '--size', '1-4', '--processing_size', '1-4', '--complete', complete]
    greedy, query = [_run_depth_limit(*args, '--depth_limit', depth_limit, '--greedy_counter', greedy_counter)
                     for greedy_counter in ['yes', 'no']]
    assert greedy and greedy == query

    for greedy_counter in ['yes', 'no']:
        args_counter = args + ['--greedy_counter', greedy_counter]
        assert _run_depth_limit(*args_counter, '--depth_limit', '50') == _run_depth_limit(*args_counter)
