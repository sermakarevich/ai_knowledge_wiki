# **Limitations.** The catalog comparison uses one

**Limitations.** The catalog comparison uses one training
seed and the matched control is evaluated on a recovered
gallery; no full joint fine-tuning or backward-compatible
training baseline is available. The external retrieval baselines retain their own preprocessing and do not receive the
same in-domain fine-tuning, so their performance differences are not isolated training effects. The full externalbaseline suite covers only Retailer A. Unpackaged produce
remains difficult under appearance-only matching (Supplementary Sec. S5). The shelf setting adds detector errors
and query shift without shelf-specific adaptation. Longitudinal query-model upgrades remain untested. Finally, the
reported 29.94 ms path does not include an independently
measured foreground-removal cost, VLM measurements
use network-served inference, and exact FAISS search at
the evaluated scale does not establish behavior for substantially larger distributed catalogs.

**Future** **work.** Appearance-ambiguous PIDs may benefit
from shelf context, store assortment, metadata, or other
multimodal cues without moving catalog vectors. Larger
galleries motivate approximate or distributed search and
lightweight local rerankers. Catalog preservation outside
grocery retrieval remains to be examined.

**6. Conclusion**

We studied exact-product retrieval by adapting the shopperquery pathway while retaining pretrained catalog embeddings. Catalog-space hard negatives aid fine-grained discrimination, and image-only R@1 reaches 85 _._ 64%. The
dimension-matched catalog-control result reveals no statistically significant primary R@1 improvement in the evaluated run. Catalog reuse thereby avoids collection-wide reembedding after query-model updates.

**References**

[1] Xiang An, Jiankang Deng, Kaicheng Yang, Jiawei Li, Ziy
ong Feng, Jia Guo, Jing Yang, and Tongliang Liu. Unicom:
Universal and compact representation learning for image retrieval. In _International Conference on Learning Represen-_
_tations_, 2023.

[2] Yalong Bai, Yuxiang Chen, Wei Yu, Linfang Wang, and Wei

Zhang. Products-10k: A large-scale product recognition
dataset. _arXiv preprint arXiv:2008.10545_, 2020.

[3] Niccol`o Biondi, Federico Pernici, Simone Ricci, and Alberto

Del Bimbo. Stationary representations: Optimally approximating compatibility and implications for improved model

8

replacements. In _Proceedings of the IEEE/CVF Conference_
_on Computer Vision and Pattern Recognition_, 2024.

[4] Mateusz Budnik and Yannis Avrithis. Asymmetric metric learning for knowledge transfer. In _Proceedings_ _of_
_the IEEE/CVF Conference_ _on Computer_ _Vision and Pattern_
_Recognition_, pages 8228–8238, 2021.

[5] Mathilde Caron, Hugo Touvron, Ishan Misra, Herv´e J´egou,

Julien Mairal, Piotr Bojanowski, and Armand Joulin. Emerging properties in self-supervised vision transformers. In
_Proceedings_ _of_ _the_ _IEEE/CVF_ _International_ _Conference_ _on_
_Computer Vision_, 2021.

[6] Patrick Follmann, Tobias B¨ottger, Philipp H¨artinger, Re
becca K¨onig, and Markus Ulrich. MVTec D2S: Densely
segmented supermarket dataset. In _European Conference on_
_Computer Vision_, pages 569–585, 2018.

[7] Alessandro Franco, Davide Maltoni, and Stefano Papi. Gro
cery product detection and recognition. _Expert Systems with_
_Applications_, 81:163–176, 2017.

[8] Daniel Gatis. rembg: A tool to remove image backgrounds. [https://github.com/danielgatis/](https://github.com/danielgatis/rembg)
[rembg, 2020.](https://github.com/danielgatis/rembg) Software.

[9] Marian George and Christian Floerkemeier. Recognizing
products: A per-exemplar multi-label image classification
approach. In _European_ _Conference_ _on_ _Computer_ _Vision_,
pages 440–455, 2014.

[10] Eran Goldman, Roei Herzig, Aviv Eisenschtat, Jacob Gold
berger, and Tal Hassner. Precise detection in densely packed
scenes. In _Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_
_Computer Vision and Pattern Recognition_, 2019.

[11] Google AI for Developers. Gemini 2.5 flash. [https:](https://ai.google.dev/gemini-api/docs/models)
[//ai.google.dev/gemini-api/docs/models,](https://ai.google.dev/gemini-api/docs/models)
2025. Official model documentation.

[12] Albert Gordo, Jon Almaz´an, J´erˆome Revaud, and Diane Lar
lus. End-to-end learning of deep visual representations for
image retrieval. _International_ _Journal_ _of_ _Computer_ _Vision_,
124(2):237–254, 2017.

[13] Ruiqi Guo, Philip Sun, Erik Lindgren, Quan Geng, David

Simcha, Felix Chern, and Sanjiv Kumar. Accelerating largescale inference with anisotropic vector quantization. In _Pro-_
_ceedings_ _of_ _the_ _37th_ _International_ _Conference_ _on_ _Machine_
_Learning_, pages 3887–3896, 2020.

[14] Edward J. Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen
Zhu, Yuanzhi Li, Shean Wang, Lu Wang, and Weizhu Chen.
LoRA: Low-rank adaptation of large language models. In _In-_
_ternational Conference on Learning Representations_, 2022.

[15] Chao Jia, Yinfei Yang, Ye Xia, Yi-Ting Chen, Zarana Parekh,

Hieu Pham, Quoc V. Le, Yun-Hsuan Sung, Zhen Li, and Tom
Duerig. Scaling up visual and vision-language representation
learning with noisy text supervision. In _Proceedings_ _of_ _the_
_38th_ _International_ _Conference_ _on_ _Machine_ _Learning_, pages
4904–4916, 2021.

[16] Jeff Johnson, Matthijs Douze, and Herv´e J´egou. Billionscale similarity search with GPUs. _IEEE_ _Transactions_ _on_
_Big Data_, 2019.

[17] Leonid Karlinsky, Joseph Shtok, Yochay Tzur, and Asaf

Tzadok. Fine-grained recognition of thousands of object categories with single-example training. In _Proceedings of the_

_IEEE Conference on Computer Vision and Pattern Recogni-_
_tion_, 2017.

[18] Prannay Khosla, Piotr Teterwak, Chen Wang, Aaron Sarna,

Yonglong Tian, Phillip Isola, Aaron Maschinot, Ce Liu, and
Dilip Krishnan. Supervised contrastive learning. In _Ad-_
_vances in Neural Information Processing Systems_, 2020.

[19] Yikun Liu, Yajie Zhang, Jiayin Cai, Xiaolong Jiang, Yao Hu,

Jiangchao Yao, Yanfeng Wang, and Weidi Xie. LamRA:
Large multimodal model as your advanced retrieval assistant.
In _Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_
_Vision and Pattern Recognition_, pages 4015–4025, 2025.

[20] Qiang Meng, Chixiang Zhang, Xiaoqiang Xu, and Feng

Zhou. Learning compatible embeddings. In _Proceedings_
_of the IEEE/CVF International Conference on Computer Vi-_
_sion_, pages 9939–9948, 2021.

[21] Michele Merler, Carolina Galleguillos, and Serge Belongie.

Recognizing groceries in situ using in vitro training data.
In _Proceedings of the IEEE Conference on Computer Vision_
_and Pattern Recognition_, 2007.

[22] Kevin Musgrave, Serge Belongie, and Ser-Nam Lim. A met
ric learning reality check. In _European Conference on Com-_
_puter Vision_, 2020.

[23] Maxime Oquab, Timoth´ee Darcet, Th´eo Moutakanni, Huy V.

Vo, Marc Szafraniec, Vasil Khalidov, Pierre Fernandez,
Daniel Haziza, Francisco Massa, Alaaeldin El-Nouby, Mahmoud Assran, Nicolas Ballas, Wojciech Galuba, Russell
Howes, Po-Yao Huang, Shang-Wen Li, Ishan Misra, Michael
Rabbat, Vasu Sharma, Gabriel Synnaeve, Hu Xu, Herv´e
J´egou, Julien Mairal, Patrick Labatut, Armand Joulin, and
Piotr Bojanowski. DINOv2: Learning robust visual features
without supervision. _Transactions on Machine Learning Re-_
_search_, 2024.

[24] Tan Pan, Furong Xu, Xudong Yang, Sifeng He, Chen Jiang,

Qingpei Guo, Feng Qian, Xiaobo Zhang, Yuan Cheng, Lei
Yang, and Wei Chu. Boundary-aware backward-compatible
representation via adversarial learning in image retrieval. In
_Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vi-_
_sion and Pattern Recognition_, pages 15201–15210, 2023.

[25] Filip Radenovi´c, Ahmet Iscen, Giorgos Tolias, Yannis

Avrithis, and Ondˇrej Chum. Revisiting oxford and paris:
Large-scale image retrieval benchmarking. In _Proceedings_
_of_ _the_ _IEEE_ _Conference_ _on_ _Computer_ _Vision_ _and_ _Pattern_
_Recognition_, 2018.

[26] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya

Ramesh, Gabriel Goh, Sandhini Agarwal, Girish Sastry,
Amanda Askell, Pamela Mishkin, Jack Clark, Gretchen
Krueger, and Ilya Sutskever. Learning transferable visual
models from natural language supervision. In _Proceedings_
_of the 38th International Conference on Machine_ _Learning_,
pages 8748–8763, 2021.

[27] Joseph Redmon and Ali Farhadi. Yolov3: An incremental

improvement. _arXiv_, 2018.

[28] Seonguk Seo, Mustafa Gokhan Uzunbas, Bohyung Han,

Sara Cao, and Ser-Nam Lim. Metric compatible training for
online backfilling in large-scale retrieval. In _Proceedings of_
_the_ _IEEE/CVF_ _Winter_ _Conference_ _on_ _Applications_ _of_ _Com-_
_puter Vision_, pages 1537–1545, 2025.

9

[29] Xiaohui Shen, Zhe Lin, Jonathan Brandt, and Ying Wu. Mo
bile product image search by automatic query object extraction. In _European_ _Conference_ _on_ _Computer_ _Vision_, pages
114–127, 2012.

[30] Yantao Shen, Yuanjun Xiong, Wei Xia, and Stefano Soatto.

Towards backward-compatible representation learning. In
_Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vi-_
_sion and Pattern Recognition_, pages 6368–6377, 2020.

[31] Alon Shoshan, Ori Linial, Nadav Bhonker, Elad Hirsch, Lior

Zamir, Igor Kviatkovsky, and G´erard Medioni. Asymmetric
image retrieval with cross model compatible ensembles. In
_Proceedings of_ _the_ _IEEE/CVF_ _Winter_ _Conference on Appli-_
_cations of Computer Vision_, pages 1–11, 2024.

[32] Oriane Sim´eoni, Huy V. Vo, Maximilian Seitzer, Federico

Baldassarre, Maxime Oquab, Cijo Jose, Vasil Khalidov,
Marc Szafraniec, Seung Eun Yi, Michael Ramamonjisoa,
Francisco Massa, Daniel Haziza, Luca Wehrstedt, Jianyuan
Wang, Timoth´ee Darcet, Th´eo Moutakanni, Leonel Sentana,
Claire Roberts, Andrea Vedaldi, Jamie Tolan, John Brandt,
Camille Couprie, Julien Mairal, Herve Jegou, Patrick Labatut, and Piotr Bojanowski. DINOv3. _Transactions on Ma-_
_chine Learning Research_, 2026.

[33] Kihyuk Sohn. Improved deep metric learning with multi
class n-pair loss objective. In _Advances in Neural Informa-_
_tion Processing Systems_, 2016.

[34] Yifan Sun, Changmao Cheng, Yuhan Zhang, Chi Zhang,

Liang Zheng, Zhongdao Wang, and Yichen Wei. Circle loss:
A unified perspective of pair similarity optimization. In _Pro-_
_ceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vision_
_and Pattern Recognition_, 2020.

[35] Alessio Tonioni and Luigi Di Stefano. Domain invariant hierarchical embedding for grocery products recognition. _Computer_ _Vision_ _and_ _Image_ _Understanding_, 182:81–
92, 2019.

[36] Michael Tschannen, Alexey Gritsenko, Xiao Wang, Muham
mad Ferjad Naeem, Ibrahim Alabdulmohsin, Nikhil
Parthasarathy, Talfan Evans, Lucas Beyer, Ye Xia, Basil
Mustafa, Olivier J. H´enaff, Jeremiah Harmsen, Andreas
Steiner, and Xiaohua Zhai. SigLIP 2: Multilingual
vision-language encoders with improved semantic understanding, localization, and dense features. _arXiv_ _preprint_
_arXiv:2502.14786_, 2025.

[37] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszko
reit, Llion Jones, Aidan N. Gomez, Lukasz Kaiser, and Illia
Polosukhin. Attention is all you need. In _Advances in Neural_
_Information Processing Systems_, 2017.

[38] Timmy S. T. Wan, Jun-Cheng Chen, Tzer-Yi Wu, and Chu
Song Chen. Continual learning for visual search with
backward consistent feature embedding. In _Proceedings_ _of_
_the IEEE/CVF Conference_ _on Computer_ _Vision and Pattern_
_Recognition_, pages 16702–16711, 2022.

[39] Eric Xing, Abby Stylianou, Robert Pless, and Nathan Jacobs.

QuARI: Query adaptive retrieval improvement. In _Advances_
_in Neural Information Processing Systems_, 2025.

[40] Yandan Yang, Lu Sheng, Xiaolong Jiang, Haochen Wang,

Dong Xu, and Xianbin Cao. IncreACO: Incrementally
learned automatic check-out with photorealistic exemplar

augmentation. In _Proceedings of the IEEE/CVF Winter Con-_
_ference on Applications of Computer Vision_, 2021.

[41] Xiaohua Zhai, Xiao Wang, Basil Mustafa, Andreas Steiner,
