# **History** **retrieval.** We measure visual consistency

**History** **retrieval.** We measure visual consistency between the first and second visits to the same camera view
under different history settings. Retrieving history by camera pose gives the best scores on all four consistency metrics
(Tab. 4).

![](../images/source-p8-11.png)

![](../images/source-p8-12.png)

![](../images/source-p8-13.png)

![](../images/source-p8-14.png)

![](../images/source-p8-15.png)

![](../images/source-p8-16.png)

![](../images/source-p8-17.png)

![](../images/source-p8-18.png)

![](../images/source-p8-19.png)

![](../images/source-p8-20.png)

**5. Conclusion**

We presented JiT-World, an agentic world model that builds
new regions as users explore and keeps the world evolving outside the camera view. A box interface connects the
world state that agents construct and modify to the video
model that generates its visual detail. Agents specify object layouts and behavior in a shared 3D world, and the
video model learns to follow 2D boxes from object tracks
in real videos. In our experiments, boxes reduce the cost of
constructing regions and interactions compared with coarse
meshes. The world engine preserves the effects of user and
NPC actions in its state, so the video model can show those
effects when the camera returns, even if the actions occurred
out of sight. JiT-World provides a promising baseline for
open-ended world models driven by coding agents. Worlds
no longer need to be authored in advance: JiT-World builds
them on demand, just in time for wherever the user goes.

8

**Limitations.** Limited resources constrained the scale of
our video model training, which contributes to imperfections in appearance and fine-grained motion. Nevertheless,
we believe the results still show that the proposed framework can support on-demand construction and persistent interactions within a single world.

**References**

[1] Shuai Bai, Yuxuan Cai, Ruizhe Chen, Keqin Chen, Xionghui

Chen, Zesen Cheng, et al. Qwen3-VL technical report. _arXiv_
_preprint arXiv:2511.21631_, 2025. 2

[2] Shuai Bai, Keqin Chen, Xuejing Liu, Jialin Wang, Wenbin

Ge, Sibo Song, Kai Dang, Peng Wang, Shijie Wang, Jun
Tang, Humen Zhong, Yuanzhi Zhu, Mingkun Yang, Zhaohai Li, Jianqiang Wan, Pengfei Wang, Wei Ding, Zheren
Fu, Yiheng Xu, Jiabo Ye, Xi Zhang, Tianbao Xie, Zesen
Cheng, Hang Zhang, Zhibo Yang, Haiyang Xu, and Junyang Lin. Qwen2.5-VL technical report. _arXiv_ _preprint_
_arXiv:2502.13923_, 2025. 2

[3] Andreas Blattmann, Tim Dockhorn, Sumith Kulal, Daniel

Mendelevitch, Maciej Kilian, Dominik Lorenz, Yam Levi,
Zion English, Vikram Voleti, Adam Letts, Varun Jampani,
and Robin Rombach. Stable video diffusion: Scaling latent video diffusion models to large datasets. _arXiv preprint_
_arXiv:2311.15127_, 2023. 3

[4] Jake Bruce, Michael D. Dennis, Ashley Edwards, Jack

Parker-Holder, Yuge Shi, Edward Hughes, Matthew Lai,
Aditi Mavalankar, Richie Steigerwald, Chris Apps, Yusuf
Aytar, Sarah Bechtle, Feryal M. P. Behbahani, Stephanie
C. Y. Chan, Nicolas Heess, Lucy Gonzalez, Simon Osindero, Sherjil Ozair, Scott E. Reed, Jingwei Zhang, Konrad
Zolna, Jeff Clune, Nando de Freitas, Satinder Singh, and
Tim Rockt¨aschel. Genie: Generative interactive environments. In _International_ _Conference_ _on_ _Machine_ _Learning_,
pages 4603–4623, 2024. 3

[5] Yiwen Chen, Guosheng Lin, and Chi Zhang. Code world

model: Coding agent as world brain. _arXiv_ _preprint_
_arXiv:2608.25927_, 2026. 2, 3

[6] Decart, Julian Quevedo, Quinn McIntyre, Spruce Campbell,

Xinlei Chen, and Robert Wachen. Oasis: A universe in a
transformer. [https://oasis-model.github.io/,](https://oasis-model.github.io/)
2024. 2, 3

[7] Guian Fang, Shengju Qian, Dongyue Lu, Junchao Huang,

Lutao Jiang, Xin Wang, Yiren Song, Li Jiang, and
Mike Zheng Shou. SolarRenderer: Few-step generative reference rendering. _arXiv preprint arXiv:2610.28630_, 2026. 6,
7

[8] Shaoheng Fang, Yiqun Mei, Hanwen Jiang, Xin Sun, Haitian

Zheng, Hao Tan, Kalyan Sunkavalli, Georgios Pavlakos,
Qixing Huang, and Yiwei Hu. AgiWorld: An agentic video
world model for building persistent worlds. _arXiv_ _preprint_
_arXiv:2611.02341_, 2026. 3

[9] Weixi Feng, Wanrong Zhu, Tsu-Jui Fu, Varun Jampani, Ar
jun R. Akula, Xuehai He, Sugato Basu, Xin Eric Wang,
and William Yang Wang. LayoutGPT: Compositional visual
planning and generation with large language models. In _Ad-_
_vances in Neural Information Processing Systems_, 2023. 3

[10] Ruiyuan Gao, Kai Chen, Enze Xie, Lanqing Hong, Zhen
guo Li, Dit-Yan Yeung, and Qiang Xu. MagicDrive: Street
view generation with diverse 3D geometry control. In _In-_
_ternational_ _Conference_ _on_ _Learning_ _Representations_, 2024.
3

[11] Zelin Gao, Qiuyu Wang, Jiapeng Zhu, Jingye Chen, Zichen

Liu, Qingyan Bai, Jiahao Wang, et al. Infinite worlds
with versatile interactions. _arXiv preprint arXiv:2607.07534_,
2026. 3

[12] Yuchao Gu, Guian Fang, Yuxin Jiang, Weijia Mao, Song

Han, Han Cai, and Mike Zheng Shou. AnyFlow: Any-step
video diffusion model with on-policy flow map distillation.
_arXiv preprint arXiv:2605.13724_, 2026. 7

[13] Yuwei Guo, Ceyuan Yang, Anyi Rao, Zhengyang Liang,

Yaohui Wang, Yu Qiao, Maneesh Agrawala, Dahua Lin, and
Bo Dai. AnimateDiff: Animate your personalized text-toimage diffusion models without specific tuning. In _Interna-_
_tional Conference on Learning Representations_, 2024. 3

[14] Hao He, Yinghao Xu, Yuwei Guo, Gordon Wetzstein, Bo

Dai, Hongsheng Li, and Ceyuan Yang. CameraCtrl: Enabling camera control for video diffusion models. In _Inter-_
_national Conference on Learning Representations_, 2025. 3

[15] Kang He, Wenshuo Peng, Zihui Gao, Jiaming Tan, Kaipeng

Zhang, and Yongtao Ge. Sekai2: From world exploration to interactive world modeling. _arXiv_ _preprint_
_arXiv:2608.09449_, 2026. 6

[16] Ziniu Hu, Ahmet Iscen, Aashi Jain, Thomas Kipf, Yisong

Yue, David A. Ross, Cordelia Schmid, and Alireza Fathi.
SceneCraft: An LLM agent for synthesizing 3D scene as
blender code. _arXiv preprint arXiv:2403.01248_, 2024. 2

[17] Junchao Huang, Guian Fang, Shengju Qian, Xianghao Kong,

Zhuoran Zhao, Wei Huang, Yihua Du, Zixin Zhang, Justin
Cui, Yuchao Gu, Yukang Chen, Xinting Hu, Tianyu He,
Shaoshuai Shi, Zhuotao Tian, Xin Wang, Mike Zheng Shou,
and Li Jiang. SolarWM: Open data and scalable training for long-horizon video world models. _arXiv_ _preprint_
_arXiv:2609.02886_, 2026. 3, 7

[18] Ziqi Huang, Fan Zhang, Xiaojie Xu, Yinan He, Jiashuo Yu,

Ziyue Dong, Qianli Ma, Nattapol Chanpaisit, Chenyang Si,
Yuming Jiang, Yaohui Wang, Xinyuan Chen, Ying-Cong
Chen, Limin Wang, Dahua Lin, Yu Qiao, and Ziwei Liu.
VBench++: Comprehensive and versatile benchmark suite
for video generative models. _IEEE Transactions on Pattern_
_Analysis and Machine Intelligence_, 2025. 7

[19] Zehuan Huang, Tianxing Xu, Chunli Peng, Cheng Zhang,

Zeyi Zheng, Yifei Song, Zekai Gu, Zhipeng Yu, Peng Wang,
and Yanpei Cao. EdenLive: Real-time generative rendering
from any visual reference. [https://vast-eden.ai/](https://vast-eden.ai/?p=edenlive)
[?p=edenlive, 2026.](https://vast-eden.ai/?p=edenlive) 6, 7

[20] Zheng-Hui Huang, Guixu Lin, Jiacheng Lin, Yi-Chuan

Huang, Ruihan Yu, Muyao Niu, Siqi Yang, Yu-Lun Liu,
Yung-Yu Chuang, Kaipeng Zhang, and Zhixiang Wang. Programmable world model. _arXiv preprint arXiv:2609.10540_,
2026. 3

[21] Weijie Kong, Qi Tian, Zijian Zhang, Rox Min, Zuozhuo

Dai, Jin Zhou, Jiangfeng Xiong, Xin Li, Bo Wu, Jianwei Zhang, Kathrina Wu, Qin Lin, Junkun Yuan, Yanxin

9

Long, Aladdin Wang, Andong Wang, Changlin Li, Duojun
Huang, Fang Yang, Hao Tan, Hongmei Wang, Jacob Song,
Jiawang Bai, Jianbing Wu, Jinbao Xue, Joey Wang, Kai
Wang, Mengyang Liu, Pengyu Li, Shuai Li, Weiyan Wang,
Wenqing Yu, Xinchi Deng, Yang Li, Yi Chen, Yutao Cui,
Yuanbo Peng, Zhentao Yu, Zhiyu He, Zhiyong Xu, Zixiang
Zhou, Zunnan Xu, Yangyu Tao, Qinglin Lu, Songtao Liu,
Daquan Zhou, Hongfa Wang, Yong Yang, Di Wang, Yuhong
Liu, Jie Jiang, and Caesar Zhong. HunyuanVideo: A systematic framework for large video generative models. _arXiv_
_preprint arXiv:2412.03603_, 2024. 3

[22] Yuheng Li, Haotian Liu, Qingyang Wu, Fangzhou Mu, Jian
wei Yang, Jianfeng Gao, Chunyuan Li, and Yong Jae Lee.
GLIGEN: Open-set grounded text-to-image generation. In
_Proceedings_ _of_ _the_ _IEEE/CVF_ _Conference_ _on_ _Computer_ _Vi-_
_sion and Pattern Recognition_, pages 22511–22521, 2023. 3

[23] Zhen Li, Chuanhao Li, Xiaofeng Mao, Shaoheng Lin, Ming

Li, Shitian Zhao, et al. Sekai: A video dataset towards world
exploration. In _Advances in Neural Information Processing_
_Systems_, 2025. 6

[24] Shilong Liu, Zhaoyang Zeng, Tianhe Ren, Feng Li, Hao

Zhang, Jie Yang, Qing Jiang, Chunyuan Li, Jianwei Yang,
Hang Su, Jun Zhu, and Lei Zhang. Grounding DINO: Marrying DINO with grounded pre-training for open-set object
detection. _arXiv preprint arXiv:2303.05499_, 2023. 7

[25] Wan-Duo Kurt Ma, John P. Lewis, and W. Bastiaan Kleijn.

TrailBlazer: Trajectory control for diffusion-based video
generation. In _SIGGRAPH_ _Asia_ _Conference_ _Papers_, pages
97:1–97:11, 2024. 3

[26] Xiaofeng Mao, Peijia Lin, Shaohao Rui, Yibo Zhang, Haibin

Wan, and Weijie Ma. LynnReal-Omni: Native multimodal video generation for agentic visual workflows. _arXiv_
_preprint arXiv:2609.15863_, 2026. 6, 7

[27] MiniMax. MiniMax-H3. [https://github.com/](https://github.com/MiniMax-AI/MiniMax-H3)
[MiniMax-AI/MiniMax-H3, 2026.](https://github.com/MiniMax-AI/MiniMax-H3) 5

[28] Joon Sung Park, Joseph C. O’Brien, Carrie J. Cai, Mered
ith Ringel Morris, Percy Liang, and Michael S. Bernstein.
Generative agents: Interactive simulacra of human behavior.
In _Proceedings_ _of_ _the_ _ACM_ _Symposium_ _on_ _User_ _Interface_
_Software and Technology_, pages 2:1–2:22, 2023. 3

[29] Nicholas Pfaff, Thomas Cohn, Sergey Zakharov, Rick

Cory, and Russ Tedrake. SceneSmith: Agentic generation of simulation-ready indoor scenes. _arXiv_ _preprint_
_arXiv:2602.09153_, 2026. 2, 3

[30] Runjia Qian, Zile Wang, Jihai Zhang, Kai Zou, Wei Yu, Jiax
ing Li, Zexiang Liu, Yaokun Li, Fei Kang, Kaichen Huang,
Mengyin An, Haobo Zhang, Biao Jiang, Jiahua Wang,
Haofeng Sun, Yang Liu, and Yangguang Li. Matrix-Game
3.5: Enhancing real-time streaming interactive world models with patch memory. _arXiv_ _preprint_ _arXiv:2608.29910_,
2026. 2, 3

[31] Robbyant Team, Zelin Gao, Qiuyu Wang, Yanhong Zeng,

Jiapeng Zhu, Ka Leong Cheng, et al. Advancing open-source
world models. _arXiv preprint arXiv:2601.20540_, 2026. 6, 7

[32] Wenqiang Sun, Haiyu Zhang, Haoyuan Wang, Junta Wu,

Zehan Wang, Zhenwei Wang, Yunhong Wang, Jun Zhang,
Tengfei Wang, and Chunchao Guo. WorldPlay: Towards

long-term geometric consistency for real-time interactive
world modeling. _arXiv preprint arXiv:2512.14614_, 2025. 2,
3

[33] Team Wan et al. Wan: Open and advanced large-scale video

generative models. _arXiv preprint arXiv:2503.20314_, 2025.
3

[34] Dani Valevski, Yaniv Leviathan, Moab Arar, and Shlomi

Fruchter. Diffusion models are real-time game engines.
In _International_ _Conference_ _on_ _Learning_ _Representations_,
2025. 3

[35] Vikram Voleti, Chun-Han Yao, Mark Boss, Adam Letts,

David Pankratz, Dmitry Tochilkin, Christian Laforte, Robin
Rombach, and Varun Jampani. SV3D: novel multi-view synthesis and 3D generation from a single image using latent
video diffusion. In _European_ _Conference_ _on_ _Computer_ _Vi-_
_sion_, pages 439–457, 2024. 3

[36] Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar,

Chaowei Xiao, Yuke Zhu, Linxi Fan, and Anima Anandkumar. Voyager: An open-ended embodied agent with large
language models. _Transactions_ _on_ _Machine_ _Learning_ _Re-_
_search_, 2024. 3

[37] Jiawei Wang, Yuchen Zhang, Jiaxin Zou, Yan Zeng, Guo
qiang Wei, Liping Yuan, and Hang Li. Boximator: Generating rich and controllable motions for video synthesis. In _In-_
_ternational Conference on Machine Learning_, pages 52274–
52289, 2024. 3

[38] Weiyun Wang, Zhangwei Gao, Lixin Gu, Hengjun Pu, Long
