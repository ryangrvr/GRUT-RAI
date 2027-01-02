"""Exploratory second refinement for first two residuals, first disagreement and mean."""
from box import batch
if __name__=='__main__':
    batch([(128,32,s,19.27,.05,32) for s in (0,1,2,3)],4)
