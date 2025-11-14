# SlipVectorAnalysis


## Description
  
Computes the velocity gradient tensor per atom from neighbors velocities and positions.
  
See the following publication for details:

  > J. A. Zimmerman, C. L. Kelchner, P. A. Klein, J. C. Hamilton, and S. M. Foiles
  > *Surface Step Effects on Nanoindentation*
  > Physical Review Letters (2001), Volume *87*, Pages 165507
  > [https://doi.org/10.1103/PhysRevLett.87.165507](https://doi.org/10.1103/PhysRevLett.87.165507)
    
## Parameters 

| GUI name                        | Python name       | Description                                                      | Default Value |
|---------------------------------|-------------------|------------------------------------------------------------------|---------------|
| **Cutoff radius**               | `cutoff`          | Cutoff radius for fetching neighbors positions                   | `4.0`         |
|---------------------------------|-------------------|------------------------------------------------------------------|---------------|
| **Crystal structure**           | `structure`       | Crystal structure for nearest neighbors finder (BCC or FCC )     | `FCC`         |


## GUI Screenshot

![Example Screenshot](examples/test_slip_vector_analysis.png)
  
## Installation

- OVITO Pro [integrated Python interpreter](https://docs.ovito.org/python/introduction/installation.html#ovito-pro-integrated-interpreter):
  ```
  ovitos -m pip install --user git+https://github.com/lafourcadep/SlipVectorAnalysis.git
  ``` 
  The `--user` option is recommended and [installs the package in the user's site directory](https://pip.pypa.io/en/stable/user_guide/#user-installs).

- Other Python interpreters or Conda environments:
  ```
  pip install git+https://github.com/lafourcadep/SlipVectorAnalysis.git
  ```

## Technical information / dependencies

- Tested on OVITO version 3.14.0

## Contact

Paul Lafourcade paul.lafourcade@cea.fr
