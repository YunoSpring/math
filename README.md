# YunoSpring Mathematics

[日本語](#日本語) · [ORCID](https://orcid.org/0009-0008-8745-1395) · [X](https://x.com/migamiash) · [History](history.md)

## 001 · A Six-Row Determinant Built from Four Values

**Preprint** · 27 December 2026 · Version 1.0 · [Zenodo](https://doi.org/10.5281/zenodo.25684790)

Take four numbers. For each pair, write down its sum and product. Where do the differences come from?

Set $v_{ij}=(1,b_i+b_j,b_i b_j)$ and let $0$ denote a row of three zeros. The row order fixes the sign.

$$
\det\begin{pmatrix}
v_{12}&0\\
v_{34}&0\\
0&v_{13}\\
0&v_{24}\\
-v_{14}&-v_{14}\\
-v_{23}&-v_{23}
\end{pmatrix}
=-2\prod_{1\le i<j\le 4}(b_j-b_i).
$$

Each difference is a factor because the rows become dependent when two values coincide. The second proof explains the coefficient. Only two terms survive a Laplace expansion, and each contributes the negative of the Vandermonde product.

[Read the signed paper · English pp. 1–2, Japanese pp. 3–4](publications/001-six-row-determinant/six_rows.pdf) · [Identity](publications/001-six-row-determinant/X_EN01.png) · [Proof sketch](publications/001-six-row-determinant/X_EN02.png)

### Check every coefficient

From the repository root, run the [verification script](publications/001-six-row-determinant/verify_identity.py) with Python 3. It requires only the standard library.

```sh
python3 publications/001-six-row-determinant/verify_identity.py
```

On Windows, use `py -3` in place of `python3`. The script expands the determinant and the product separately over the integers. A successful run prints the following line.

```text
All coefficients agree. 24 nonzero monomials.
```

## 日本語

### 001 · 四つの値から作る六行の行列式

四つの数を二つずつ選び、和と積を並べると、行列式には六つの差が現れます。なぜ差が全部そろうのか。なぜ係数が −2 なのか。短いノートに二通りの証明を収めました。

標数が2でない体では、六行が独立になるのは四つの値がすべて異なるときに限ります。標数2では行列式は常に零です。

[署名済みの論文・日本語は3〜4ページ](publications/001-six-row-determinant/six_rows.pdf) · [公式の図](publications/001-six-row-determinant/X_JA01.png) · [証明の概略](publications/001-six-row-determinant/X_JA02.png) · [検算コード](publications/001-six-row-determinant/verify_identity.py)

上のコマンドで、左右を別々に展開し、整数係数をすべて比較できます。非零の単項式は24個です。確認したいのは数値例だけでなく、恒等式そのものです。

### Citation and files · 引用と原本

YunoSpring (2026). *A Six-Row Determinant Built from Four Values* (Version 1.0) [Preprint]. Zenodo. [https://doi.org/10.5281/zenodo.25684790](https://doi.org/10.5281/zenodo.25684790)

[All ten files](publications/001-six-row-determinant/) · [SHA-256 manifest](publications/001-six-row-determinant/SHA256SUMS.txt) · [Timestamp response](publications/001-six-row-determinant/SHA256SUMS.txt.tsr) · [Citation metadata](CITATION.cff)

The signed PDF, figures, code and verification files mirror the Zenodo release. The self-signed certificate identifies the signing key. For an independent comparison, use the [archived record](https://zenodo.org/records/25684790).

公開ファイルはZenodo掲載版と同一です。自己署名証明書は署名鍵の照合用です。照合の基準には上記の公開記録をご利用ください。

AI tools assisted with drafting, independent derivation and computational checks. No claim of priority is made.  
起草・独立した導出・計算の検査にAIを使用しました。優先性を主張しません。

[CC BY 4.0](LICENSE) · [License terms](https://creativecommons.org/licenses/by/4.0/)
