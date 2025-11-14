from ovito.data import DataCollection, NearestNeighborFinder
from ovito.pipeline import ModifierInterface
from traits.api import Float, Bool, Map
import numpy as np

class SlipVectorAnalysis(ModifierInterface):

    structure = Map({"FCC": 12, "BCC": 8}, label="Crystal Structure")
#    normalize = Bool(False, label="Apply normalization by number of slipped vectors.")

    def modify(self, data: DataCollection, frame: int, **kwargs):
        
        if 'Displacement' not in data.particles:
            raise RuntimeError(
                "Missing required particle properties: 'Displacement'.\n"
                "Please make sure to perform the displacement vector calculation prior to this analysis."
            )
        slipdir = np.zeros((data.particles.count,3))
        slipmag = np.zeros((data.particles.count))
        finder = NearestNeighborFinder(self.structure_, data)
        neigh_idx, neigh_vec = finder.find_all()
        displ = data.particles['Displacement']
        for index in range(data.particles.count):
            yield 'Calculating velocity gradient tensor'
            delta_displ = displ[neigh_idx[index]]-displ[index]
            slipdir[index] = -np.sum(delta_displ,axis=0)
            slipmag[index] = np.linalg.norm(slipdir[index])
            # if (self.normalize):
            #     slipdir[index] /= nslipped
            #     slipmag[index] /= nslipped
        data.particles_.create_property("sdir", data=slipdir)
        data.particles_.create_property("smag", data=slipmag)
