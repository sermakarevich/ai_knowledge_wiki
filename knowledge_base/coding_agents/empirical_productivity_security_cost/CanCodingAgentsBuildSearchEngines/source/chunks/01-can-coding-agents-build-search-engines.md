# **Can Coding Agents Build Search Engines?**

# **Can Coding Agents Build Search Engines?**

**Jianlyu Chen** [1] _[,]_ [2] _[,]_ [8] _[†]_ **, Bingyu Yan** [2] _[†]_ **, Haoran Jin** [1] _[,]_ [2] _[,]_ [8] _[†]_ **, Niklas Muennighoff** [3] **, Jianjin Zhang** [2] **, Nan Wang** [4] **,**

**Jiahao Wang** [2] _[,]_ [5] **, Lei Xiong** [2] _[,]_ [6] **, Siqi Bao** [7] **, Chaozhuo Li** [2] **, Qiwei Ye** [2] **, Defu Lian** [1] _[,]_ [8] _[∗]_ **, Zheng Liu** [2] _[,]_ [9] _[‡∗]_


1University of Science and Technology of China 2Beijing Academy of Artificial Intelligence 3Stanford University
4Independent 5Institute of Automation, Chinese Academy of Sciences 6Renmin University of China
7Hong Kong University of Science and Technology 8State Key Laboratory of Cognitive Intelligence
9Hong Kong Polytechnic University


_†_ Equal contribution _‡_ Project lead _∗_ Corresponding authors



![](../images/source-p1-1.png)

**60**


**50**


**40**


**30**


**20**


**10**


**0**


|52.7 48.4 Claude Code Codex|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|Col29|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|
|**48.4**<br>**46.4**<br>**45.9**<br><br> <br><br><br>|||||||||||||||||||||||||||||
|||||**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|**42.5**<br>**Proprietary**<br>**Open-weight**|
|||||**42.5**<br>**Proprietary**<br>**Open-weight**|||||||||||||||||||||||||
|||||**42.5**<br>**Proprietary**<br>**Open-weight**|||||||||||||||||||||||||
|||||||||||**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|**27.6**<br>**26.6**<br>~~**25.4**~~|
|||||||||||**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|
|||||||||||**19.5**<br>**18.6**<br>**18.4**<br>**16.4**<br>~~**15.3**~~<br>|||||||||||||||||||
|||||||||||||||||||||||~~**13.1**~~|~~**13.1**~~|~~**13.1**~~|~~**13.1**~~|~~**13.1**~~|~~**13.1**~~|~~**13.1**~~|
|||||||||||||||||||||||~~**13.1**~~|||||||
|||||||||||||||||||||||~~**13.1**~~|||||||
||||||||||||||||||||||||||||||



**Claude**
**Fable 5.2**









**Claude**
**Opus 5.5**



**GPT-6.1**

**Sol**



**GPT-6**

**Astra**



**GPT-6.1**

**Terra**



**DeepSeek**
**V4.1 Flash**



**Kimi**
**K3.1 Pro**



**Kimi**

**K3**



**Step 5**
**Preview**



**MiMo-**
**V2.6-Pro**



**GLM**



**GLM** **GLM 5.3**

**5.3** **Flash**



**Flash**



**MiMo-**
**V2.6-Flash**



**GPT-6**

**Luna**



**Figure** **1** Overall Score@1 (%) across all 47 Search-Engine Bench tasks for the 14 evaluated agent configurations,
covering six proprietary models in solid bars and eight open-weight models in hatched bars. Each model runs at its
highest available reasoning effort. Search-Engine Bench remains challenging: Claude Fable 5.2 with Claude Code leads
at 52.7%, all other configurations stay below 50%, and all open-weight models score below 30%.


1
