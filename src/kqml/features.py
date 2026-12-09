"""Feature pipeline of KQML-Liver (all statistics fit on the training split only)."""
from __future__ import annotations

import numpy as np
from sklearn.decomposition import FactorAnalysis, PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.experimental import enable_iterative_imputer  # noqa: F401
from sklearn.impute import IterativeImputer
from sklearn.preprocessing import StandardScaler


class FeaturePipeline:
    """mode: 'proj' = PCA(7)+FA(7)+LDA(1) (original); 'raw' = scaled raw features; 'raw+proj' = both.
    transform: 'xcosx' = x*cos(x) (original) or 'none'.  psi: final scaling x *= psi*pi (original 0.502 / 0.5).
    """

    def __init__(self, mode: str = "proj", transform: str = "xcosx", psi: float | None = 0.502,
                 n_pca: int = 7, n_fa: int = 7, random_state: int = 42):
        self.mode, self.transform, self.psi = mode, transform, psi
        self.n_pca, self.n_fa, self.rs = n_pca, n_fa, random_state

    def fit(self, X, y):
        self.imputer = IterativeImputer(random_state=self.rs).fit(X)
        Xi = self.imputer.transform(X)
        self.scaler = StandardScaler().fit(Xi)
        Xs = self.scaler.transform(Xi)
        if self.mode in ("proj", "raw+proj"):
            self.pca = PCA(n_components=self.n_pca, random_state=self.rs).fit(Xs)
            self.fa = FactorAnalysis(n_components=self.n_fa, random_state=self.rs).fit(Xs)
            self.lda = LinearDiscriminantAnalysis(n_components=1).fit(Xs, y)
        return self

    def transform_np(self, X) -> np.ndarray:
        Xs = self.scaler.transform(self.imputer.transform(X))
        parts = []
        if self.mode in ("raw", "raw+proj"):
            parts.append(Xs)
        if self.mode in ("proj", "raw+proj"):
            parts += [self.pca.transform(Xs), self.fa.transform(Xs), self.lda.transform(Xs)]
        return np.concatenate(parts, axis=1)

    def transform_torch(self, X):
        """Exactly the tensor ops of the original notebook (cell 17)."""
        import torch
        Z = torch.tensor(self.transform_np(X), dtype=torch.float32)
        if self.transform == "xcosx":
            Z *= torch.cos(Z)
        if self.psi is not None:
            Z *= (self.psi * np.pi)
        return Z
