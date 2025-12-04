# Diabetes Prediction

数据列以及其含义如下：

| 列名 | 含义说明 |
|------|--------|
| **`id`** | 受试者的唯一标识符（ID），用于区分不同个体，无实际健康意义。 |
| **`age`** | 年龄，单位为岁（years）。是许多疾病风险的重要预测因子。 |
| **`alcohol_consumption_per_week`** | 每周酒精摄入量，通常以“标准饮酒单位”（如杯、克酒精）表示。过高摄入与肝病、高血压等相关。 |
| **`physical_activity_minutes_per_week`** | 每周中等及以上强度身体活动的总时间（分钟）。反映运动习惯，与心血管健康密切相关。 |
| **`diet_score`** | 饮食质量评分，数值越高通常代表饮食越健康（如富含蔬果、全谷物，低加工食品）。具体评分标准依研究而定。 |
| **`sleep_hours_per_day`** | 每日平均睡眠时长（小时）。睡眠不足或过多均可能增加慢性病风险。 |
| **`screen_time_hours_per_day`** | 每天使用电子屏幕的时间（如看电视、电脑、手机等，单位：小时），常作为久坐行为的指标。 |
| **`bmi`** | 身体质量指数（Body Mass Index），计算公式：体重（kg）÷ 身高²（m²）。用于评估体重是否正常（<18.5 偏瘦，18.5–24.9 正常，≥25 超重）。 |
| **`waist_to_hip_ratio`** | 腰臀比（Waist-to-Hip Ratio, WHR），即腰围 ÷ 臀围。反映腹部脂肪堆积程度，WHR 越高，代谢和心血管风险越大。 |
| **`systolic_bp`** | 收缩压（Systolic Blood Pressure），单位 mmHg。心脏收缩时的最高血压，≥140 mmHg 通常视为高血压。 |
| **`diastolic_bp`** | 舒张压（Diastolic Blood Pressure），单位 mmHg。心脏舒张时的最低血压，≥90 mmHg 为高血压标准之一。 |
| **`heart_rate`** | 静息心率（Resting Heart Rate），单位：次/分钟。过高（如 >100）可能提示心血管问题或压力状态。 |
| **`cholesterol_total`** | 总胆固醇（Total Cholesterol），单位通常是 mg/dL 或 mmol/L。包括 HDL、LDL 和其他脂蛋白胆固醇之和。 |
| **`hdl_cholesterol`** | 高密度脂蛋白胆固醇（HDL-C），俗称“好胆固醇”。水平越高，心血管保护作用越强（理想值 >60 mg/dL）。 |
| **`ldl_cholesterol`** | 低密度脂蛋白胆固醇（LDL-C），俗称“坏胆固醇”。水平过高易导致动脉粥样硬化。 |
| **`triglycerides`** | 甘油三酯（Triglycerides），血液中的一种脂肪。高水平与肥胖、糖尿病、心血管疾病相关。 |
| **`gender`** | 性别，通常为 Male（男）、Female（女），有时包含 Other 或未指定。性别影响多种疾病风险。 |
| **`ethnicity`** | 种族或民族背景（如 White, Black, Asian, Hispanic 等）。某些族群有更高的特定疾病遗传或社会风险。 |
| **`education_level`** | 教育程度（如：小学、中学、本科、研究生等）。常作为社会经济地位（SES）的代理变量，与健康行为和结果相关。 |
| **`income_level`** | 收入水平（如：低、中、高；或具体年收入区间）。影响医疗可及性、饮食质量、居住环境等。 |
| **`smoking_status`** | 吸烟状态，常见分类：<br>• Never（从不）<br>• Former（已戒烟）<br>• Current（当前吸烟）<br>吸烟是心血管疾病和癌症的主要危险因素。 |
| **`employment_status`** | 就业状态，如：<br>• Employed（在职）<br>• Unemployed（失业）<br>• Retired（退休）<br>• Student（学生）<br>与心理健康、收入、日常活动相关。 |
| **`family_history_diabetes`** | 糖尿病家族史（是/否）。一级亲属（父母、兄弟姐妹）有糖尿病会显著增加个人患病风险。 |
| **`hypertension_history`** | 高血压病史（是/否）。指是否曾被医生诊断为高血压。 |
| **`cardiovascular_history`** | 心血管疾病病史（是/否），包括心肌梗死、心绞痛、中风、心力衰竭等。 |
