import numpy as np


def real_frequency(column_target, domain_target,num):

    """
    Compute the real frequency distribution of attribute A.

    Parameters
    ----------
    column_target : pandas Series
        Target attribute values.
    domain_target : int
        Domain size of attribute A.

    Returns
    -------
    freq_real : numpy array
        Real frequency distribution of A.
    """



    freq_real = np.zeros(domain_target)

    values, freqs = np.unique(column_target.values, return_counts=True)

    freq_real[values - 1] = freqs

    freq_real = freq_real / num

    return freq_real




def conditional_probs(column_sensitive,column_target,domain_sensitive,domain_target):
    """
    Compute conditional probability table P(A | S).

    Parameters
    ----------
    column_sensitive : pandas Series
        Sensitive attribute S.

    column_target : pandas Series
        Target attribute A.

    domain_sensitive : int
        Domain size of S.

    domain_target : int
        Domain size of A.

    Returns
    -------
    conditional_probs : ndarray
        Conditional probability table P(A | S),
        shape = (domain_sensitive, domain_target)
    """

    # joint_counts[s,a] = N(S=s, A=a)
    joint_counts = np.zeros((domain_sensitive, domain_target), dtype=int)

    for s, a in zip(column_sensitive, column_target):
        joint_counts[s - 1, a - 1] += 1

    # marginal_sensitive[s] = N(S=s)
    marginal_sensitive = joint_counts.sum(axis=1)

    # conditional_probs[s,a] = P(A=a | S=s)
    conditional_probs = np.zeros_like(joint_counts, dtype=float)

    mask = marginal_sensitive > 0

    conditional_probs[mask] = (
        joint_counts[mask] /
        marginal_sensitive[mask, None]
    )

    conditional_probs[~mask] = np.nan

    return conditional_probs