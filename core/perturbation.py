import random
import numpy as np
def GRR(value,p,domain_target):
    possible_values = list(range(1,domain_target+1))
    coin = random.random()
    if coin < p :
        return value
    else :
        possible_values.remove(value)
        return random.choice(possible_values)
    
#encode
def Encode(value,domain):
    array = np.zeros(domain)
    array[value-1] = 1
    return array


#perturb
'''
def OUE(en_value,domain):
   for i in range(domain):#perturb bit by bit
       if (en_value[i]==1):
           coin = random.random()
           if coin >= 1/2:
               en_value[i] = 0
       else:
           coin = random.random()
           if coin < q:
               en_value[i] = 1
   return en_value
'''
def OUE(en_value,p, q):
    en_value = np.asarray(en_value)
    rand = np.random.random(en_value.shape)
    prob = np.where(en_value == 1, p, q)
    return (rand < prob).astype(np.int8)

def calibrate_parameters_oue(alpha, beta, exp_epsilon, tol=1e-12):
    """
    Calibrate perturbation parameters p and q based on inherent uncertainty.

    Parameters
    ----------
    alpha : float
        Upper bound of inherent uncertainty.
    beta : float
        Lower bound of inherent uncertainty.
    exp_epsilon : float
        e^{epsilon}, privacy budget in exponential form.
    tol : float, optional
        Numerical tolerance, default 1e-12.

    Returns
    -------
    p : float
        Probability of keeping original value (for GRR/OUE).
    q : float
        Probability of randomizing to another value.
    """

    if alpha <= beta * exp_epsilon + tol:
        p = 1.0
        q = 0.0
    else:
        p = 0.5
        q = (alpha - beta * exp_epsilon) / ((exp_epsilon - 1) + 2 * (alpha - beta * exp_epsilon))

    return p, q


def calibrate_parameters_grr(alpha,beta,exp_eps,d):
    p = min(
        ((1 - alpha) - (1 - beta) * exp_eps) /
        ((1 - d * alpha) - (1 - d * beta) * exp_eps),
        1.0
    )
    q = (1 - p) / (d - 1)
    return p,q