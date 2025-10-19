#!/usr/bin/env python3
"""
Claide High-Quality Development Bluebook Loader (v1.2)
企业级AI驱动开发体系标准自动加载工具
版权所有 © 2025 灵境万象智能科技有限公司

该脚本自动加载Claude高质量开发蓝皮书，为AI协作提供完整的企业级开发框架。
"""

import os
import sys
import json
import argparse
import subprocess
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class ClaudeBluebookLoader:
    """Claude蓝皮书加载器 - 企业级AI驱动开发体系"""

    def __init__(self, project_root: str = None):
        self.project_root = Path(project_root) if project_root else Path.cwd()
        self.bluebook_path = self.project_root / "docs" / "claude-bluebook"
        self.cache_file = self.project_root / ".claude-bluebook-cache.json"
        self.system_prompt_file = self.project_root / ".claude" / "system-prompt.md"

        # 蓝皮书版本
        self.bluebook_version = "1.2.0"
        self.copyright_holder = "灵境万象智能科技有限公司"

        # 初始化数据结构
        self.bluebook_data = {
            "version": self.bluebook_version,
            "copyright": f"版权所有 © 2025 {self.copyright_holder}",
            "timestamp": datetime.now().isoformat(),
            "project_root": str(self.project_root),
            "main_docs": {},
            "prompt_templates": {},
            "quality_standards": {},
            "workflow": {},
            "governance": {},
            "tools": {}
        }

    def load_bluebook(self) -> Dict:
        """加载完整的蓝皮书内容"""
        logger.info(f"📘 Loading Claude High-Quality Development Bluebook v{self.bluebook_version}")

        # 创建必要的目录
        self._ensure_directories()

        # 加载各个组件
        self._load_main_docs()
        self._load_prompt_templates()
        self._load_quality_standards()
        self._load_development_workflow()
        self._load_governance_framework()
        self._load_toolchain()
        self._load_project_context()

        logger.info("✅ Bluebook loaded successfully!")
        return self.bluebook_data

    def _ensure_directories(self):
        """确保必要的目录存在"""
        directories = [
            self.project_root / ".claude",
            self.project_root / "docs" / "claude-bluebook",
            self.project_root / "prompts",
            self.project_root / "ai_feedback",
            self.project_root / "governance"
        ]

        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)

    def _load_main_docs(self):
        """加载主要文档 - 基于蓝皮书v1.2结构"""
        main_docs = {
            "overview": self._get_v12_overview(),
            "collaboration_model": self._get_collaboration_model(),
            "development_phases": self._get_development_phases(),
            "quality_gates": self._get_quality_gates(),
            "prompt_standards": self._get_prompt_standards(),
            "version_control": self._get_version_control(),
            "best_practices": self._get_best_practices(),
            "quality_metrics": self._get_quality_metrics()
        }

        self.bluebook_data["main_docs"] = main_docs

    def _get_v12_overview(self) -> str:
        """获取v1.2蓝皮书概述"""
        return f"""# Claude 高质量开发蓝皮书 (v1.2)

## 📖 蓝皮书概述

本蓝皮书为学习助手 Pro 2.0 项目的 AI 驱动开发提供完整的方法论、工具和流程指导，确保 Claude 能够高效、高质量地完成开发任务。

### 🎯 核心理念

- **AI 驱动开发**: Claude 作为主要开发者，人类提供指导和质量把控
- **质量内建**: 每个开发阶段都有明确的质量标准和自动化检查
- **文档即合约**: 所有设计决策和接口定义都通过文档化形式固定
- **迭代优化**: 基于反馈持续改进开发流程和AI协作模式

### 🏗️ 企业级特性

- **版权所有**: © 2025 {self.copyright_holder}
- **质量门控**: 6阶段质量检查体系
- **自动化验证**: CI/CD集成和自动提交
- **持续反馈**: AI Feedback Loop机制

### 📚 文档结构

```
docs/claude-bluebook/
├── README.md                 # 概述和导航
├── 01-workflow/             # Claude 协作开发流程
├── 02-prompt-engineering/   # Claude 提示词工程标准
├── 03-quality-system/       # 质量保障体系
├── 04-project-structure/    # Claude 项目结构标准
├── 05-documentation/        # 文档驱动开发
├── 06-ai-integration/       # AI 功能开发规范
├── 07-frontend/            # 前端开发标准
├── 08-backend/             # 后端开发标准
├── 09-observability/       # 可观测性系统
├── 10-security/            # 安全开发规范
├── 11-deployment/          # 部署运维规范
├── 12-team-collaboration/  # 团队协作模式
├── 13-maintenance/         # 维护优化流程
└── governance/             # AI治理与合规体系
```

### 🚀 快速开始

1. **理解项目背景**: 阅读项目上下文文档
2. **熟悉开发流程**: 查看协作模型和开发阶段
3. **掌握提示词标准**: 学习提示词工程提高协作效率
4. **遵循质量标准**: 按照质量体系确保交付质量

### 🔄 版本信息

- **当前版本**: v1.2.0
- **发布日期**: 2025-01-18
- **版权所有**: © 2025 {self.copyright_holder}

---

*本蓝皮书是学习助手 Pro 2.0 项目 AI 驱动开发的核心指导文档，所有开发活动都应遵循本蓝皮书的规范和流程。*

---

## 🎯 Claude 自动加载指令

使用以下指令自动加载蓝皮书上下文：
```bash
python3 scripts/claude-bluebook-loader.py --auto-load
```

或直接运行：
```bash
./claude.sh
```

---

## 📊 质量指标概览

### 开发效率指标
- **需求理解时间**: ≤ 30分钟
- **方案设计时间**: ≤ 2小时
- **编码实现速度**: ≥ 50 LOC/小时
- **缺陷修复时间**: ≤ 1小时

### 质量指标
- **一次通过率**: ≥ 85%
- **返工次数**: ≤ 2次
- **代码质量评分**: ≥ B级
- **用户满意度**: ≥ 4.5/5

### 协作效果指标
- **沟通轮次**: ≤ 5轮
- **理解准确率**: ≥ 95%
- **需求变更率**: ≤ 10%
"""

    def _get_collaboration_model(self) -> str:
        """获取协作模型"""
        return '''# Claude 协作开发模型

## 🤝 人机协作模式

### 角色定义

#### Claude 角色职责
- **主要开发者**: 执行编码、设计、测试等核心开发任务
- **技术专家**: 提供技术方案建议和最佳实践指导
- **质量检查员**: 自我检查代码质量和标准符合性
- **文档编写者**: 自动生成和更新相关技术文档

#### 人类角色职责
- **产品经理**: 定义需求和验收标准
- **技术总监**: 把控技术方向和架构决策
- **质量保证**: 评审交付成果和提供反馈
- **项目管理**: 协调资源和控制进度

## 🔄 开发阶段划分

### 1. 需求理解阶段 (Requirement Understanding)
**Claude 任务**:
- 深入分析用户需求文档
- 识别技术实现要点
- 评估开发复杂度和风险
- 提出澄清问题

**质量标准**:
- 需求理解准确率 ≥ 95%
- 技术要点识别完整性 ≥ 90%
- 风险评估合理性

### 2. 方案设计阶段 (Solution Design)
**Claude 任务**:
- 设计技术实现方案
- 选择合适的技术栈
- 制定开发计划
- 识别潜在问题

**质量标准**:
- 方案技术可行性
- 设计模式合理性
- 开发计划详细性

### 3. 编码实现阶段 (Implementation)
**Claude 任务**:
- 按照设计方案编码
- 遵循代码规范
- 实现核心功能
- 编写单元测试

**质量标准**:
- 代码符合规范要求
- 功能实现完整性
- 测试覆盖率 ≥ 80%

### 4. 质量验证阶段 (Quality Validation)
**Claude 任务**:
- 执行自动化测试
- 检查代码质量
- 生成测试报告
- 修复发现缺陷

**质量标准**:
- 所有测试通过
- 代码质量评分 ≥ B级
- 关键缺陷数量 = 0

### 5. 交付部署阶段 (Delivery & Deployment)
**Claude 任务**:
- 准备部署文件
- 执行部署脚本
- 验证部署结果
- 生成部署报告

**质量标准**:
- 部署成功率 = 100%
- 服务可用性 ≥ 99.9%
- 性能指标达标

## 📊 协作效率指标

### 开发效率指标
- **需求理解时间**: ≤ 30分钟
- **方案设计时间**: ≤ 2小时
- **编码实现速度**: ≥ 50 LOC/小时
- **缺陷修复时间**: ≤ 1小时

### 质量指标
- **一次通过率**: ≥ 85%
- **返工次数**: ≤ 2次
- **代码质量评分**: ≥ B级
- **用户满意度**: ≥ 4.5/5

### 协作效果指标
- **沟通轮次**: ≤ 5轮
- **理解准确率**: ≥ 95%
- **需求变更率**: ≤ 10%

## 🎯 协作最佳实践

### 需求沟通最佳实践
1. **明确输入**: 提供完整的需求文档和示例
2. **及时反馈**: 快速响应Claude的澄清问题
3. **标准格式**: 使用统一的需求描述格式
4. **边界明确**: 清楚定义功能范围和限制

### 方案评审最佳实践
1. **技术导向**: 以技术可行性为主要评审标准
2. **风险意识**: 重点关注潜在风险和应对方案
3. **扩展性**: 考虑未来扩展和维护需求
4. **标准化**: 遵循既定的技术标准和规范

## 📈 持续改进机制

### 效果评估
- **周度回顾**: 评估协作效率和交付质量
- **月度总结**: 分析趋势和识别改进机会
- **季度优化**: 调整协作流程和工具配置

### 流程优化
- **瓶颈识别**: 分析协作中的效率瓶颈
- **工具升级**: 持续更新和优化开发工具
- **标准完善**: 根据实践经验完善协作标准
'''

    def _get_development_phases(self) -> str:
        """获取开发阶段管理"""
        return '''# 开发阶段管理

## 🚀 项目开发阶段划分

### Phase 1: AI 解析引擎建设 (Weeks 1-4)
#### 目标
构建高效的 AI 解析引擎，实现试卷内容的智能提取和结构化。

#### 主要任务
1. **Week 1: 基础架构搭建**
   - 设置异步任务处理系统 (Celery + Redis)
   - 集成 PaddleOCR 和 LayoutLMv3
   - 建立文件存储和处理管道
   - 实现基础的 PDF 预处理

2. **Week 2: OCR 引擎开发**
   - 实现混合文本提取算法
   - 集成 pix2tex/Mathpix 公式识别
   - 开发图像提取和关联算法
   - 建立置信度评估机制

3. **Week 3: 题目识别系统**
   - 训练 LayoutLMv3 题目检测模型
   - 实现题目边界识别算法
   - 开发选项提取逻辑
   - 建立题目结构化输出

4. **Week 4: 质量优化和测试**
   - 性能优化和并行处理
   - 建立质量评估指标
   - 完整的集成测试
   - 文档和 API 规范

#### 交付物
- ✅ 高性能 PDF 解析引擎 (≤30秒/份)
- ✅ 题目自动提取 API (准确率≥90%)
- ✅ 图像和公式识别服务
- ✅ 异步任务管理系统

### Phase 2: 智能分类系统 (Weeks 5-8)
#### 目标
实现题目和试卷的智能分类，提供精准的知识点标注和难度评估。

#### 主要任务
1. **Week 5: 向量化系统**
   - 集成 bge-m3 嵌入模型
   - 建立 PostgreSQL + pgvector 数据库
   - 实现题目向量化处理
   - 开发相似度计算算法

2. **Week 6: 分类算法开发**
   - 训练多标签分类模型
   - 实现知识点自动标注
   - 开发难度评估算法
   - 建立分类置信度评估

3. **Week 7: 相似题目推荐**
   - 实现 Faiss 向量检索
   - 开发相似题目匹配算法
   - 建立推荐评分机制
   - 优化检索性能

4. **Week 8: 人工审核界面**
   - 开发分类结果审核界面
   - 实现批量修正功能
   - 建立审核反馈机制
   - 完善用户交互体验

#### 交付物
- ✅ 智能分类 API (准确率≥85%)
- ✅ 知识点自动标注系统
- ✅ 相似题目推荐引擎
- ✅ 人工审核工作流

### Phase 3: AI 助教系统 (Weeks 9-12)
#### 目标
开发智能助教系统，提供个性化的学习辅导和解题指导。

#### 主要任务
1. **Week 9: 核心对话引擎**
   - 集成 Qwen3:32b 模型
   - 实现 HINT/EXPLAIN/PLAN 三种模式
   - 开发上下文管理系统
   - 建立对话状态追踪

2. **Week 10: 个性化辅导逻辑**
   - 实现学习风格适配
   - 开发难度动态调整
   - 建立学习路径规划
   - 集成错题历史分析

3. **Week 11: 交互界面开发**
   - 设计对话界面 UI/UX
   - 实现实时对话功能
   - 开发语音输入/输出
   - 建立多轮对话管理

4. **Week 12: 辅导效果优化**
   - 实现辅导效果评估
   - 开发学习进度追踪
   - 建立家长报告系统
   - 优化响应速度和质量

#### 交付物
- ✅ AI 助教对话引擎
- ✅ 三种辅导模式实现
- ✅ 个性化学习路径
- ✅ 家长监控系统

### Phase 4: 推荐系统完善 (Weeks 13-16)
#### 目标
完善智能推荐系统，提供个性化的学习建议和内容推荐。

#### 主要任务
1. **Week 13: 用户画像系统**
   - 开发学习行为分析
   - 实现能力评估模型
   - 建立兴趣偏好识别
   - 完善用户标签系统

2. **Week 14: 推荐算法开发**
   - 实现协同过滤算法
   - 开发基于内容的推荐
   - 建立混合推荐模型
   - 优化推荐多样性

3. **Week 15: 推荐系统优化**
   - 实现实时推荐更新
   - 开发 A/B 测试框架
   - 建立推荐效果评估
   - 优化推荐性能

4. **Week 16: 系统集成和优化**
   - 完整系统集成测试
   - 性能调优和优化
   - 用户体验优化
   - 部署和上线准备

#### 交付物
- ✅ 个性化推荐引擎
- ✅ 用户画像分析系统
- ✅ 推荐效果评估框架
- ✅ 完整的上线版本

## 📅 阶段管理流程

### 阶段启动流程
1. **需求确认** (第1天)
2. **技术准备** (第1-2天)
3. **任务分解** (第2-3天)

### 阶段执行流程
1. **日常开发** (每周一至周四)
2. **周度检查** (每周五)
3. **阶段验收** (阶段最后一周)

### 阶段交付标准
1. **功能完整性**: 所有计划功能100%实现
2. **质量达标**: 代码质量评分≥B级，测试覆盖率≥80%
3. **文档齐全**: 完整的技术文档和用户手册
4. **性能达标**: 满足所有性能指标要求

## 🎯 阶段质量控制

### 质量检查点
- **周度检查**: 每周五检查进度和质量
- **里程碑检查**: 每两周进行深度质量评估
- **阶段验收**: 阶段结束前进行全面质量检查

### 质量标准
1. **代码质量**: 遵循编码规范，通过静态代码检查
2. **功能测试**: 所有功能通过自动化测试
3. **性能测试**: 满足预定义的性能指标
4. **安全检查**: 通过安全漏洞扫描
'''

    def _get_quality_gates(self) -> str:
        """获取质量门控体系"""
        return '''# 质量门控体系

## 🎯 质量门控概述

质量门控是确保项目交付质量的核心机制，通过在关键节点设置检查点，只有满足预设质量标准才能进入下一阶段。

### 门控原则
- **预防为主**: 在问题发生前进行预防性检查
- **自动化优先**: 优先使用自动化工具进行检查
- **持续监控**: 在整个开发过程中持续质量监控
- **及时反馈**: 快速发现和纠正质量问题

## 🚪 质量门控检查点

### 1. 需求理解门控 (Requirement Gate)
**检查时机**: 需求分析完成后，开始设计前

**检查标准**:
- ✅ 需求理解准确率 ≥ 95%
- ✅ 技术要点识别完整性 ≥ 90%
- ✅ 风险评估完整性 100%
- ✅ 澄清问题全部解决

### 2. 设计方案门控 (Design Gate)
**检查时机**: 设计方案完成后，开始编码前

**检查标准**:
- ✅ 技术方案可行性 100%
- ✅ 架构设计合理性 ≥ 90%
- ✅ 接口设计完整性 100%
- ✅ 安全考虑充分性 ≥ 95%

### 3. 编码质量门控 (Code Quality Gate)
**检查时机**: 代码提交前，合并到主分支前

**检查标准**:
- ✅ 代码规范符合率 100%
- ✅ 静态代码检查通过率 100%
- ✅ 单元测试覆盖率 ≥ 80%
- ✅ 代码复杂度 ≤ 10

### 4. 功能测试门控 (Functionality Gate)
**检查时机**: 功能开发完成后，集成测试前

**检查标准**:
- ✅ 功能完整性 100%
- ✅ API接口正确性 100%
- ✅ 数据一致性 100%
- ✅ 错误处理完整性 ≥ 95%

### 5. 性能门控 (Performance Gate)
**检查时机**: 集成测试完成后，预发布前

**检查标准**:
- ✅ API响应时间 P95 ≤ 3秒
- ✅ 页面加载时间 ≤ 3秒
- ✅ 并发处理能力 ≥ 1000用户
- ✅ 内存使用率 ≤ 80%

### 6. 安全门控 (Security Gate)
**检查时机**: 预发布前，生产部署前

**检查标准**:
- ✅ 安全漏洞扫描通过率 100%
- ✅ 依赖安全检查通过率 100%
- ✅ 认证授权测试通过率 100%
- ✅ 数据保护合规性 100%

## 📊 质量度量指标

### 代码质量指标
- **可维护性指数**: ≥ 80
- **技术债务比例**: ≤ 5%
- **代码重复率**: ≤ 3%
- **圈复杂度**: ≤ 10

### 测试质量指标
- **单元测试覆盖率**: ≥ 80%
- **集成测试覆盖率**: ≥ 60%
- **端到端测试覆盖率**: ≥ 40%
- **缺陷检测率**: ≥ 90%

### 性能指标
- **API响应时间 P50**: ≤ 1s
- **API响应时间 P95**: ≤ 3s
- **API响应时间 P99**: ≤ 5s
- **并发用户数**: ≥ 1000

## 🔄 质量改进循环

### 问题识别
1. **自动化监控**: 持续监控质量指标
2. **异常检测**: 自动识别质量异常
3. **趋势分析**: 分析质量变化趋势
4. **根因分析**: 深入分析问题根源

### 改进措施
1. **即时修复**: 快速修复发现的质量问题
2. **流程优化**: 改进开发流程和工具
3. **标准更新**: 根据实践经验更新质量标准
4. **培训提升**: 提升团队质量意识和技能
'''

    def _get_prompt_standards(self) -> str:
        """获取提示词工程标准"""
        return '''# Claude 提示词工程标准

## 🎯 提示词设计原则

### 1. 清晰性原则 (Clarity Principle)
- **明确目标**: 每个提示词都有明确、具体的目标
- **无歧义表达**: 使用准确、无歧义的语言表达需求
- **边界清晰**: 明确定义任务范围和限制条件
- **预期明确**: 清楚说明期望的输出格式和质量标准

### 2. 结构化原则 (Structure Principle)
- **逻辑分层**: 按照逻辑层次组织提示词内容
- **模块化设计**: 将复杂任务分解为独立的子任务
- **标准化格式**: 使用统一的提示词格式和模板
- **可读性优先**: 便于人类理解和机器解析

### 3. 可操作性原则 (Actionability Principle)
- **具体可行**: 提供具体可执行的指令
- **步骤明确**: 将任务分解为明确的执行步骤
- **工具指定**: 明确指定使用的工具和方法
- **检查标准**: 提供明确的完成标准和验证方法

## 📝 提示词标准格式

### 基础提示词模板
```markdown
# 任务标题

## 背景上下文
[提供必要的背景信息和上下文]

## 具体任务
### 主要目标
[明确说明要完成的主要目标]

### 具体要求
1. [要求1]
2. [要求2]
3. [要求3]

## 输出格式
[详细说明期望的输出格式]

## 质量标准
[明确的质量要求和验收标准]

## 注意事项
[需要特别注意的事项和限制]

## 参考资源
[相关的参考资料或示例]
```

### 复杂任务提示词模板
```markdown
# 复杂任务: [任务名称]

## 🎯 总体目标
[明确说明总体目标和预期成果]

## 📋 任务分解
### Phase 1: [阶段1名称]
- **目标**: [阶段1的具体目标]
- **输入**: [阶段1的输入条件]
- **输出**: [阶段1的输出要求]
- **标准**: [阶段1的质量标准]

## 🔧 技术要求
- **技术栈**: [指定使用的技术栈]
- **工具**: [需要使用的工具]
- **框架**: [需要遵循的框架]

## 📊 质量控制
- **检查点**: [关键检查点]
- **验证方法**: [验证方法]
- **测试要求**: [测试要求]

## ⏰ 时间要求
- **预估时间**: [任务预估时间]
- **里程碑**: [重要里程碑时间点]

## 🚫 限制条件
- **禁止事项**: [明确禁止的操作]
- **约束条件**: [必须遵守的约束]
- **边界范围**: [任务的边界范围]
```

## 🏗️ 提示词类型分类

### 1. 分析型提示词 (Analytical Prompts)
**用途**: 用于分析现有代码、文档或问题

**标准格式**:
```markdown
# 分析任务: [分析对象]

## 分析目标
[明确说明分析的目标和用途]

## 分析维度
1. **技术维度**: [技术层面的分析要求]
2. **业务维度**: [业务层面的分析要求]
3. **质量维度**: [质量层面的分析要求]

## 分析方法
- [分析方法1]
- [分析方法2]
- [分析方法3]

## 输出要求
- **结构化输出**: 使用表格或列表形式
- **关键发现**: 重点突出关键发现
- **改进建议**: 提供具体的改进建议

## 质量标准
- 分析深度: [深度要求]
- 准确性: [准确性要求]
- 完整性: [完整性要求]
```

### 2. 开发型提示词 (Development Prompts)
**用途**: 用于具体的开发任务实现

**标准格式**:
```markdown
# 开发任务: [功能模块名称]

## 功能描述
[详细描述要开发的功能]

## 技术规范
### 前置条件
- [前置条件1]
- [前置条件2]

### 技术要求
- **框架**: [指定框架]
- **语言**: [指定语言]
- **数据库**: [数据库要求]
- **API**: [API设计要求]

### 编码规范
- **命名规范**: [命名要求]
- **代码风格**: [代码风格要求]
- **注释规范**: [注释要求]

## 实现步骤
1. [步骤1描述]
2. [步骤2描述]
3. [步骤3描述]

## 测试要求
- **单元测试**: [单元测试要求]
- **集成测试**: [集成测试要求]
- **性能测试**: [性能测试要求]

## 交付标准
- **功能完整性**: 100%功能实现
- **代码质量**: 通过静态检查
- **文档完整性**: 包含必要文档
```

## 🎨 提示词设计技巧

### 1. 角色设定技巧
在提示词开头明确设定Claude的角色，有助于提高响应质量：

```markdown
# 角色: 高级后端工程师
你是一位有5年经验的高级后端工程师，专精于FastAPI和数据库优化。

# 任务: 优化数据库查询性能
[具体任务内容...]
```

### 2. 上下文提供技巧
提供充分的上下文信息，帮助Claude更好地理解任务：

```markdown
## 项目背景
学习助手 Pro 是一个智能教育平台，主要功能包括：
- PDF试卷解析和题目提取
- 智能分类和标注
- 个性化学习推荐

## 当前问题
[具体问题描述...]

## 技术栈
- 后端: FastAPI + PostgreSQL + Redis
- 前端: Vue 3 + TypeScript + Element Plus
- AI: PaddleOCR + Qwen3
```

### 3. 示例提供技巧
提供具体的示例，帮助Claude理解期望的输出格式：

```markdown
## 输出示例
```json
{
  "status": "success",
  "data": {
    "questions": [
      {
        "id": 1,
        "content": "已知函数f(x) = x² + 2x + 1，求f(2)的值",
        "type": "calculation",
        "difficulty": 2,
        "knowledge_points": ["二次函数", "函数求值"]
      }
    ]
  }
}
```

## 📚 提示词库管理

### 提示词分类存储
```
prompts/
├── analysis/           # 分析型提示词
│   ├── code-analysis.md
│   ├── performance-analysis.md
│   └── architecture-analysis.md
├── development/        # 开发型提示词
│   ├── api-development.md
│   ├── frontend-development.md
│   └── database-development.md
├── review/            # 审查型提示词
│   ├── code-review.md
│   ├── document-review.md
│   └── security-review.md
├── optimization/       # 优化型提示词
│   ├── performance-optimization.md
│   ├── code-optimization.md
│   └── architecture-optimization.md
└── templates/         # 通用模板
    ├── basic-template.md
    ├── complex-task-template.md
    └── review-template.md
```

### 提示词版本控制
- 使用语义化版本控制 (v1.0.0)
- 记录变更历史和改进原因
- 定期评估和更新提示词效果

### 提示词效果评估
1. **准确性评估**: 输出结果是否符合预期
2. **完整性评估**: 是否覆盖所有要求
3. **质量评估**: 输出质量是否达标
4. **效率评估**: 完成任务的时间效率
'''

    def _get_version_control(self) -> str:
        """获取提示词版本控制"""
        return '''# 提示词版本控制

## 🏷️ 版本控制规范

### 语义化版本控制 (Semantic Versioning)
采用 [SemVer 2.0.0](https://semver.org/) 规范对提示词进行版本控制：

**版本格式**: `MAJOR.MINOR.PATCH`

- **MAJOR**: 不兼容的重大变更
- **MINOR**: 向后兼容的功能性新增
- **PATCH**: 向后兼容的问题修正

**示例**:
- `v1.0.0` - 初始版本
- `v1.1.0` - 新增功能特性
- `v1.1.1` - 修复小问题
- `v2.0.0` - 重大结构变更

### 版本生命周期管理
```mermaid
graph TD
    A[开发中] --> B[测试中]
    B --> C[稳定版]
    C --> D[维护中]
    D --> E[废弃]

    A -->|快速迭代| F[实验版]
    F --> B

    C -->|发现严重问题| G[回滚]
    G --> A
```

## 📁 版本控制目录结构

```
docs/claude-bluebook/02-prompt-engineering/
├── version-control.md           # 版本控制规范 (本文件)
├── prompts/                     # 提示词库
│   ├── v1.0.0/                 # 版本1.0.0
│   │   ├── analysis/
│   │   ├── development/
│   │   ├── review/
│   │   └── optimization/
│   ├── v1.1.0/                 # 版本1.1.0
│   │   ├── analysis/
│   │   ├── development/
│   │   ├── review/
│   │   └── optimization/
│   └── latest/                  # 最新版本 (符号链接)
│       └── ...
├── CHANGELOG.md                 # 变更日志
├── migration-guides/            # 版本迁移指南
│   ├── v1.0-to-v1.1.md
│   └── v1.1-to-v2.0.md
└── templates/                   # 版本化模板
    ├── v1.0.0/
    ├── v1.1.0/
    └── latest/
```

## 📝 变更日志管理

### CHANGELOG.md 格式标准
```markdown
# 变更日志

本文档记录提示词版本的所有重要变更。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)，
版本号遵循 [语义化版本控制](https://semver.org/lang/zh-CN/)。

## [未发布]

### 新增
- 新增性能优化提示词模板
- 增加代码质量检查标准

### 变更
- 调整分析型提示词格式

### 修复
- 修复模板中的格式错误

## [1.1.0] - 2025-01-17

### 新增
- 添加前端开发提示词模板
- 新增安全审查提示词
- 增加版本控制规范文档

### 变更
- 重构基础提示词模板结构
- 优化代码审查提示词格式
- 更新质量标准要求

### 修复
- 修复示例代码中的语法错误
- 修正文档中的格式问题

### 移除
- 移除过时的优化提示词模板

## [1.0.0] - 2025-01-10

### 新增
- 初始版本发布
- 基础提示词模板
- 分析、开发、审查、优化四类提示词
- 完整的文档结构
```

## 🔄 版本发布流程

### 1. 开发阶段
```bash
# 创建新功能分支
git checkout -b feature/new-prompt-template

# 开发和测试提示词
# 编写新提示词
# 进行本地测试
# 更新文档
```

### 2. 测试阶段
```bash
# 提交代码审查
git add .
git commit -m "feat: add new prompt template for API development"
git push origin feature/new-prompt-template

# 创建Pull Request
# 等待代码审查
# 根据反馈修改
```

### 3. 发布阶段
```bash
# 合并到主分支
git checkout main
git merge feature/new-prompt-template

# 更新版本号
# 根据变更类型更新版本号
# 更新CHANGELOG.md

# 创建发布标签
git tag -a v1.1.0 -m "Release version 1.1.0"
git push origin v1.1.0

# 更新latest符号链接
ln -sfn ./v1.1.0 ./prompts/latest
```

## 📋 版本检查清单

### 发布前检查清单
```yaml
pre_release_checklist:
  version_number:
    - 版本号符合语义化规范
    - CHANGELOG已更新
    - 所有变更已记录

  content_quality:
    - 提示词格式符合标准
    - 示例代码可执行
    - 文档完整无错误

  testing:
    - 新提示词已通过测试
    - 向后兼容性已验证
    - 性能影响已评估

  documentation:
    - 文档已更新
    - 迁移指南已准备
    - 示例已验证
```

## 🚀 版本迁移指南

### 迁移指南模板
```markdown
# 版本迁移指南: v1.0 → v1.1

## 概述
本指南帮助您从提示词版本1.0升级到1.1。

## 主要变更
### 新增功能
- 新增前端开发提示词模板
- 新增安全审查提示词

### 格式变更
- 基础模板结构调整
- 质量标准要求更新

## 迁移步骤

### 1. 备份现有提示词
```bash
cp -r prompts/v1.0.0/ backup/prompts-v1.0.0/
```

### 2. 更新提示词引用
将现有的提示词引用从 `v1.0.0` 更新到 `v1.1.0`

### 3. 测试新版本提示词
使用新的提示词模板进行测试，确保功能正常

### 4. 更新文档
更新项目文档中的提示词版本引用

## 兼容性说明
- **向后兼容**: v1.1.0与v1.0.0完全向后兼容
- **新功能**: 可以选择性地使用新功能
- **格式变更**: 旧格式仍然支持，但建议迁移到新格式
```
'''

    def _get_best_practices(self) -> str:
        """获取提示词工程最佳实践"""
        return '''# 提示词工程最佳实践

## 🎯 提示词设计最佳实践

### 1. 明确性原则 (Clarity First)

#### ✅ 好的实践
```markdown
# 任务: 实现用户认证API

## 具体要求
请实现一个JWT基础的用户认证API，包含以下端点：
- POST /api/auth/login - 用户登录
- POST /api/auth/register - 用户注册
- POST /api/auth/refresh - 刷新token

## 技术规范
- 使用FastAPI框架
- 数据库使用PostgreSQL
- 密码使用bcrypt加密
- JWT有效期24小时

## 输出格式
返回完整的Python代码文件，包含：
- API路由定义
- 数据库模型
- 认证中间件
- 错误处理

## 质量标准
- 代码必须有类型注解
- 包含完整的错误处理
- 通过静态代码检查
- 单元测试覆盖率≥80%
```

#### ❌ 避免的实践
```markdown
# 模糊的需求描述
请帮我写一个登录功能，要安全一点，最好用JWT。

## 不具体的要求
- 做个登录
- 要安全
- 用JWT吧
- 快一点
```

### 2. 结构化设计原则

#### ✅ 结构化提示词示例
```markdown
# 复杂任务: PDF试卷智能解析系统

## 🎯 总体目标
构建一个完整的PDF试卷解析系统，能够自动提取题目、识别题型、提取图像和公式。

## 📋 任务分解

### Phase 1: PDF预处理引擎
**目标**: 实现高效的PDF文档预处理
**输入**: PDF文件路径
**输出**: 结构化的页面数据
**标准**: 处理速度≤0.01s/页

**具体任务**:
1. 实现文本层提取算法
2. 集成OCR后备处理
3. 开发图像提取功能
4. 实现页面布局分析

### Phase 2: 题目识别系统
**目标**: 自动识别和提取试卷题目
**输入**: 预处理后的页面数据
**输出**: 结构化的题目数据
**标准**: 识别准确率≥90%

**具体任务**:
1. 训练LayoutLMv3模型
2. 实现题目边界检测
3. 开发选项提取算法
4. 建立置信度评估机制

## 🔧 技术要求
- **PDF处理**: PyMuPDF + pdfplumber
- **OCR引擎**: PaddleOCR
- **AI模型**: LayoutLMv3, pix2tex
- **数据库**: PostgreSQL + pgvector

## 📊 质量控制
- **性能测试**: 并发处理能力≥100文件/分钟
- **准确率测试**: 题目识别准确率≥90%
- **鲁棒性测试**: 支持扫描件和原生PDF

## ⏰ 时间要求
- **总预估**: 4周
- **里程碑**:
  - Week 1: PDF预处理引擎完成
  - Week 2: OCR集成完成
  - Week 3: 题目识别完成
  - Week 4: 系统集成和优化

## 🚫 限制条件
- 必须支持中文试卷
- 处理文件大小≤100MB
- 单次处理时间≤60秒
- 内存使用≤2GB
```

### 3. 上下文提供原则

#### ✅ 充分上下文示例
```markdown
## 项目背景
学习助手 Pro 是一个智能教育平台，主要服务于K12学生和教师。

### 核心功能模块
1. **试卷管理**: PDF试卷上传、解析、管理
2. **题目提取**: 自动识别和提取试卷题目
3. **智能分类**: 知识点标注和难度评估
4. **AI助教**: 个性化学习辅导

### 技术架构
- **后端**: FastAPI + PostgreSQL + Redis
- **前端**: Vue 3 + TypeScript + Element Plus
- **AI服务**: PaddleOCR + LayoutLMv3 + Qwen3
- **部署**: Docker + Kubernetes

### 当前状态
- 基础认证系统已完成
- PDF上传功能已实现
- 数据库模型已建立
- 需要实现题目提取功能

## 具体任务
基于现有架构，实现题目提取API接口。
```

### 4. 示例驱动原则

#### ✅ 提供具体示例
```markdown
## 输出示例

### API响应格式
```json
{
  "success": true,
  "data": {
    "paper_id": "paper_123",
    "total_questions": 10,
    "questions": [
      {
        "id": "q_001",
        "type": "single_choice",
        "content": "已知函数f(x) = x² + 2x + 1，求f(2)的值",
        "options": {
          "A": "1",
          "B": "4",
          "C": "9",
          "D": "16"
        },
        "answer": "C",
        "difficulty": 2,
        "knowledge_points": ["二次函数", "函数求值"],
        "confidence": 0.95,
        "images": [
          {
            "id": "img_001",
            "url": "/api/images/img_001.png",
            "description": "函数图像"
          }
        ]
      }
    ]
  },
  "processing_time": 2.3,
  "extraction_method": "hybrid_ocr"
}
```

### 数据库模型示例
```python
class Question(Base):
    __tablename__ = "questions"

    id = Column(String, primary_key=True)
    paper_id = Column(String, ForeignKey("papers.id"))
    type = Column(Enum(QuestionType))
    content = Column(Text)
    options = Column(JSON)
    answer = Column(String)
    difficulty = Column(Integer)
    knowledge_points = Column(ARRAY(String))
    confidence = Column(Float)
    images = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
```
```

## 🛠️ 提示词优化技巧

### 1. 渐进式细化策略

#### 第一轮: 高层需求
```markdown
# 任务: 实现试卷题目提取功能

请设计一个系统，能够从PDF试卷中自动提取题目信息。
```

#### 第二轮: 细化需求
```markdown
# 任务: 实现试卷题目提取功能 v2

## 具体要求
- 支持选择题、填空题、解答题
- 提取题目内容、选项、答案
- 识别题目中的图像和公式
- 评估题目难度
```

#### 第三轮: 详细规范
```markdown
# 任务: 实现试卷题目提取功能 v3

## 技术规范
- 使用PaddleOCR进行文字识别
- 使用LayoutLMv3进行题目检测
- 使用pix2tex进行公式识别
- 数据库使用PostgreSQL

## 性能要求
- 处理速度: ≤30秒/份试卷
- 识别准确率: ≥90%
- 支持并发处理
```

### 2. 角色扮演技巧

#### 设定专业角色
```markdown
# 角色: 高级AI工程师
你是一位有8年经验的AI工程师，专精于计算机视觉和NLP技术，曾主导多个教育AI项目的开发。

# 任务: 设计试卷解析AI系统
请基于你的专业经验，设计一个完整的试卷解析系统。
```

#### 设定质量标准
```markdown
# 质量要求
作为专业开发者，请确保：
1. 代码符合企业级标准
2. 包含完整的错误处理
3. 性能优化到位
4. 文档清晰完整
5. 安全性考虑充分
```

### 3. 约束条件明确化

#### 明确技术约束
```markdown
## 技术约束
- 必须使用异步编程模式 (async/await)
- 数据库操作必须通过SQLAlchemy ORM
- API响应时间不得超过3秒
- 内存使用量不超过1GB
- 必须支持Docker部署

## 业务约束
- 仅支持中文试卷
- 题目数量限制: 1-100题
- 文件大小限制: ≤50MB
- 并发用户限制: ≤1000人
```

#### 明确质量约束
```markdown
## 质量约束
- 单元测试覆盖率: ≥80%
- 代码复杂度: ≤15
- 静态代码检查: 0个严重问题
- API文档覆盖率: 100%
- 安全漏洞: 0个高危漏洞
```

## 📊 提示词效果评估

### 评估维度

#### 1. 准确性评估
```python
def evaluate_accuracy(prompt_response, expected_output):
    """评估提示词响应的准确性"""
    metrics = {
        'functional_correctness': check_functionality(prompt_response),
        'format_compliance': check_format(prompt_response, expected_output),
        'content_completeness': check_completeness(prompt_response),
        'technical_accuracy': check_technical_aspects(prompt_response)
    }

    return {
        'overall_score': sum(metrics.values()) / len(metrics),
        'detailed_metrics': metrics
    }
```

#### 2. 效率评估
```python
def evaluate_efficiency(start_time, end_time, token_usage):
    """评估提示词执行效率"""
    execution_time = end_time - start_time

    return {
        'execution_time': execution_time,
        'token_efficiency': token_usage / execution_time,
        'cost_effectiveness': calculate_cost(token_usage),
        'response_speed': classify_speed(execution_time)
    }
```

#### 3. 质量评估
```python
def evaluate_quality(generated_code):
    """评估生成代码质量"""
    quality_checks = {
        'code_style': check_code_style(generated_code),
        'error_handling': check_error_handling(generated_code),
        'documentation': check_documentation(generated_code),
        'test_coverage': estimate_test_coverage(generated_code),
        'security': check_security_practices(generated_code)
    }

    return quality_checks
```

### 持续改进机制

#### 反馈收集
```markdown
## 反馈问卷
请对本次Claude响应进行评价：

1. **准确性** (1-5分):
   - 是否完全理解了需求？
   - 输出是否符合预期？

2. **完整性** (1-5分):
   - 是否覆盖了所有要求？
   - 是否有遗漏的内容？

3. **质量** (1-5分):
   - 代码质量如何？
   - 是否遵循最佳实践？

4. **效率** (1-5分):
   - 响应速度如何？
   - 是否高效完成了任务？

5. **改进建议**:
   - 有哪些地方可以改进？
   - 下次如何提供更好的提示词？
```

## 🚀 高级提示词技巧

### 1. 多模态提示词
```markdown
# 多模态任务: 图文混合内容理解

## 任务描述
请分析这个试卷页面的图文内容，提取所有题目信息。

## 输入类型
- **文本内容**: OCR识别的文字
- **图像信息**: 页面中的图片、图表
- **布局信息**: 页面结构和排版

## 处理要求
1. 理解文本语义
2. 识别图像内容
3. 分析图文关系
4. 提取结构化信息

## 输出格式
结合文本和视觉信息，输出完整的题目数据。
```

### 2. 链式思考提示词
```markdown
# 链式思考: 复杂问题分解

请按以下步骤思考：

1. **问题分析**:
   - 理解问题的核心需求
   - 识别关键技术挑战
   - 分析约束条件

2. **方案设计**:
   - 提出多种技术方案
   - 评估各方案优缺点
   - 选择最优方案

3. **实现规划**:
   - 制定详细的实现步骤
   - 识别关键风险点
   - 准备应急预案

4. **质量保证**:
   - 设计测试策略
   - 定义质量标准
   - 准备验收标准

请逐步思考并输出每个阶段的结果。
```

### 3. 自我修正提示词
```markdown
# 自我修正任务: 代码优化

## 第一轮: 实现基础功能
请实现一个用户登录功能。

## 自我检查清单:
- [ ] 是否验证了输入参数？
- [ ] 是否处理了异常情况？
- [ ] 是否考虑了安全性？
- [ ] 代码是否易于维护？
- [ ] 性能是否满足要求？

## 修正要求:
如果检查发现不足，请自动修正代码，确保满足所有质量标准。
```
'''

    def _get_quality_metrics(self) -> str:
        """获取质量度量指标体系"""
        return '''# 质量度量指标体系

## 🎯 指标体系概述

质量度量指标体系是Claude驱动开发的核心量化工具，通过系统化的指标设计，实现开发过程的全方位质量监控和持续改进。

### 指标分类原则
- **SMART原则**: 具体的、可衡量的、可达成的、相关的、有时限的
- **分层管理**: 战略层、战术层、操作层指标分层设计
- **动态调整**: 根据项目阶段和目标动态调整指标权重
- **持续优化**: 基于数据反馈持续优化指标体系

## 📊 指标体系架构

```mermaid
graph TD
    A[质量指标体系] --> B[代码质量指标]
    A --> C[功能质量指标]
    A --> D[性能质量指标]
    A --> E[安全质量指标]
    A --> F[用户体验指标]
    A --> G[流程质量指标]

    B --> B1[代码规范性]
    B --> B2[可维护性]
    B --> B3[可测试性]
    B --> B4[技术债务]

    C --> C1[功能完整性]
    C --> C2[功能正确性]
    C --> C3[接口一致性]
    C --> C4[数据准确性]

    D --> D1[响应性能]
    D --> D2[吞吐性能]
    D --> D3[资源利用率]
    D --> D4[稳定性]

    E --> E1[漏洞密度]
    E --> E2[合规性]
    E --> E3[数据保护]
    E --> E4[访问控制]

    F --> F1[易用性]
    F --> F2[满意度]
    F --> F3[学习成本]
    F --> F4[错误恢复]

    G --> G1[交付效率]
    G --> G2[缺陷密度]
    G --> G3[返工率]
    G --> G4[协作效率]
```

## 🔧 代码质量指标

### 1. 代码规范性指标

#### 静态代码分析评分
```yaml
code_style_metrics:
  eslint_compliance:
    description: "ESLint规范符合率"
    target: "100%"
    measurement: "无ESLint错误的代码行数/总代码行数"
    weight: 0.3

  prettier_consistency:
    description: "代码格式一致性"
    target: "100%"
    measurement: "Prettier格式化通过率"
    weight: 0.2

  naming_convention:
    description: "命名规范符合率"
    target: "≥95%"
    measurement: "符合命名规范的标识符数量/总标识符数量"
    weight: 0.2

  type_annotation:
    description: "类型注解覆盖率"
    target: "≥90%"
    measurement: "有类型注解的函数/总函数数量"
    weight: 0.3
```

### 2. 可维护性指标

#### 可维护性指数 (Maintainability Index)
```python
def calculate_maintainability_index(code_metrics):
    """计算可维护性指数"""
    # Microsoft可维护性指数公式
    halstead_volume = code_metrics['halstead_volume']
    cyclomatic_complexity = code_metrics['cyclomatic_complexity']
    lines_of_code = code_metrics['loc']

    maintainability_index = (
        171 -
        5.2 * math.log(halstead_volume) -
        0.23 * cyclomatic_complexity -
        16.2 * math.log(lines_of_code)
    )

    # 标准化到0-100范围
    return max(0, min(100, maintainability_index))

# 可维护性等级标准
maintainability_grades = {
    'A': (85, 100),  # 优秀
    'B': (70, 84),   # 良好
    'C': (50, 69),   # 一般
    'D': (0, 49)     # 需要重构
}
```

#### 技术债务指标
```yaml
technical_debt_metrics:
  debt_ratio:
    description: "技术债务比率"
    target: "≤5%"
    measurement: "技术债务修复时间/总开发时间"
    alert_threshold: "10%"

  code_duplication:
    description: "代码重复率"
    target: "≤3%"
    measurement: "重复代码行数/总代码行数"
    alert_threshold: "5%"

  complex_methods:
    description: "复杂方法比率"
    target: "≤10%"
    measurement: "圈复杂度>15的方法数量/总方法数量"
    alert_threshold: "15%"

  long_methods:
    description: "长方法比率"
    target: "≤5%"
    measurement: "代码行数>50的方法数量/总方法数量"
    alert_threshold: "10%"
```

### 3. 可测试性指标

#### 测试覆盖率分析
```python
class TestCoverageAnalyzer:
    def __init__(self):
        self.coverage_metrics = {
            'line_coverage': 0,
            'branch_coverage': 0,
            'function_coverage': 0,
            'statement_coverage': 0
        }

    def analyze_coverage(self, coverage_report):
        """分析测试覆盖率"""
        # 解析覆盖率报告
        with open(coverage_report) as f:
            data = json.load(f)

        self.coverage_metrics.update({
            'line_coverage': data['total']['lines']['pct'],
            'branch_coverage': data['total']['branches']['pct'],
            'function_coverage': data['total']['functions']['pct'],
            'statement_coverage': data['total']['statements']['pct']
        })

    def calculate_testability_score(self):
        """计算可测试性评分"""
        weights = {
            'line_coverage': 0.3,
            'branch_coverage': 0.3,
            'function_coverage': 0.2,
            'statement_coverage': 0.2
        }

        score = sum(
            self.coverage_metrics[metric] * weight
            for metric, weight in weights.items()
        )

        return score / 100  # 转换为0-1范围
```

## 🎯 功能质量指标

### 1. 功能完整性指标

#### 需求实现率
```python
class RequirementTracker:
    def __init__(self):
        self.requirements = []
        self.implemented_features = []

    def add_requirement(self, req_id, description, priority='medium'):
        """添加需求"""
        self.requirements.append({
            'id': req_id,
            'description': description,
            'priority': priority,
            'status': 'pending',
            'implemented': False
        })

    def mark_implemented(self, req_id, implementation_details):
        """标记需求已实现"""
        for req in self.requirements:
            if req['id'] == req_id:
                req['implemented'] = True
                req['status'] = 'completed'
                req['implementation'] = implementation_details
                break

    def calculate_completion_rate(self):
        """计算需求实现率"""
        total_reqs = len(self.requirements)
        implemented_reqs = sum(1 for req in self.requirements if req['implemented'])

        return implemented_reqs / total_reqs if total_reqs > 0 else 0

    def calculate_priority_weighted_completion(self):
        """计算优先级加权完成率"""
        priority_weights = {'high': 3, 'medium': 2, 'low': 1}

        total_weight = sum(
            priority_weights.get(req['priority'], 2)
            for req in self.requirements
        )

        completed_weight = sum(
            priority_weights.get(req['priority'], 2)
            for req in self.requirements
            if req['implemented']
        )

        return completed_weight / total_weight if total_weight > 0 else 0
```

### 2. 功能正确性指标

#### 自动化测试通过率
```yaml
functional_correctness_metrics:
  unit_test_pass_rate:
    description: "单元测试通过率"
    target: "100%"
    measurement: "通过的单元测试数量/总单元测试数量"
    weight: 0.4

  integration_test_pass_rate:
    description: "集成测试通过率"
    target: "100%"
    measurement: "通过的集成测试数量/总集成测试数量"
    weight: 0.3

  e2e_test_pass_rate:
    description: "端到端测试通过率"
    target: "≥95%"
    measurement: "通过的E2E测试数量/总E2E测试数量"
    weight: 0.2

  api_test_pass_rate:
    description: "API测试通过率"
    target: "100%"
    measurement: "通过的API测试数量/总API测试数量"
    weight: 0.1
```

#### 缺陷密度分析
```python
class DefectDensityAnalyzer:
    def __init__(self):
        self.defects = []
        self.code_metrics = {}

    def add_defect(self, defect_data):
        """添加缺陷记录"""
        self.defects.append({
            'id': defect_data['id'],
            'severity': defect_data['severity'],
            'type': defect_data['type'],
            'module': defect_data['module'],
            'detected_at': defect_data['detected_at'],
            'fixed_at': defect_data.get('fixed_at'),
            'effort_to_fix': defect_data.get('effort_to_fix', 0)
        })

    def calculate_defect_density(self, kloc):
        """计算缺陷密度 (缺陷数/千行代码)"""
        total_defects = len(self.defects)
        return (total_defects / kloc) * 1000 if kloc > 0 else 0

    def calculate_severity_weighted_density(self, kloc):
        """计算严重性加权缺陷密度"""
        severity_weights = {
            'critical': 5,
            'high': 3,
            'medium': 2,
            'low': 1
        }

        weighted_defects = sum(
            severity_weights.get(defect['severity'], 1)
            for defect in self.defects
        )

        return (weighted_defects / kloc) * 1000 if kloc > 0 else 0

    def calculate_mean_time_to_repair(self):
        """计算平均修复时间"""
        fixed_defects = [
            defect for defect in self.defects
            if defect.get('fixed_at') and defect.get('effort_to_fix')
        ]

        if not fixed_defects:
            return 0

        total_effort = sum(defect['effort_to_fix'] for defect in fixed_defects)
        return total_effort / len(fixed_defects)
```

## ⚡ 性能质量指标

### 1. 响应性能指标

#### API响应时间分析
```python
class PerformanceMonitor:
    def __init__(self):
        self.response_times = []
        self.performance_thresholds = {
            'p50_target': 1.0,   # 50%请求在1秒内完成
            'p95_target': 3.0,   # 95%请求在3秒内完成
            'p99_target': 5.0    # 99%请求在5秒内完成
        }

    def record_response_time(self, response_time, endpoint, status_code):
        """记录响应时间"""
        self.response_times.append({
            'time': response_time,
            'endpoint': endpoint,
            'status_code': status_code,
            'timestamp': time.time()
        })

    def calculate_percentiles(self):
        """计算响应时间百分位数"""
        if not self.response_times:
            return {}

        times = [r['time'] for r in self.response_times]
        return {
            'p50': np.percentile(times, 50),
            'p95': np.percentile(times, 95),
            'p99': np.percentile(times, 99),
            'mean': np.mean(times),
            'median': np.median(times)
        }

    def check_performance_compliance(self):
        """检查性能合规性"""
        percentiles = self.calculate_percentiles()
        compliance = {}

        for metric, target in self.performance_thresholds.items():
            p_value = metric.replace('_target', '')
            actual = percentiles.get(p_value, float('inf'))
            compliance[metric] = actual <= target

        return compliance
```

### 2. 吞吐性能指标

#### 并发处理能力
```yaml
throughput_metrics:
  requests_per_second:
    description: "每秒请求数"
    target: "≥1000 RPS"
    measurement: "总请求数/总时间(秒)"
    alert_threshold: "<800 RPS"

  concurrent_users:
    description: "并发用户数"
    target: "≥1000"
    measurement: "同时在线用户数"
    alert_threshold: "<800"

  batch_processing_rate:
    description: "批处理速率"
    target: "≥100 files/minute"
    measurement: "处理文件数/处理时间(分钟)"
    alert_threshold: "<80 files/minute"
```

## 🔒 安全质量指标

### 1. 漏洞密度指标

#### 安全漏洞分析
```python
class SecurityVulnerabilityScanner:
    def __init__(self):
        self.vulnerabilities = []
        self.severity_weights = {
            'critical': 10,
            'high': 7,
            'medium': 4,
            'low': 1,
            'info': 0.1
        }

    def scan_vulnerabilities(self, scan_results):
        """扫描安全漏洞"""
        for vuln in scan_results:
            self.vulnerabilities.append({
                'id': vuln['id'],
                'severity': vuln['severity'],
                'category': vuln['category'],
                'description': vuln['description'],
                'remediation': vuln.get('remediation'),
                'cwe': vuln.get('cwe'),
                'cvss_score': vuln.get('cvss_score', 0)
            })

    def calculate_vulnerability_density(self, loc):
        """计算漏洞密度"""
        total_vulns = len(self.vulnerabilities)
        return (total_vulns / loc) * 1000 if loc > 0 else 0

    def calculate_risk_score(self):
        """计算风险评分"""
        total_risk = sum(
            self.severity_weights.get(vuln['severity'], 1)
            for vuln in self.vulnerabilities
        )
        return total_risk

    def get_vulnerability_distribution(self):
        """获取漏洞分布"""
        distribution = {}
        for vuln in self.vulnerabilities:
            severity = vuln['severity']
            distribution[severity] = distribution.get(severity, 0) + 1
        return distribution
```

### 2. 合规性指标

#### 安全合规检查
```yaml
security_compliance_metrics:
  owasp_compliance:
    description: "OWASP Top 10合规性"
    target: "100%"
    measurement: "通过的OWASP检查项/总检查项"
    weight: 0.4

  data_protection_compliance:
    description: "数据保护合规性"
    target: "100%"
    measurement: "符合数据保护要求的功能数/总功能数"
    weight: 0.3

  authentication_compliance:
    description: "认证合规性"
    target: "100%"
    measurement: "符合认证标准的功能数/总认证功能数"
    weight: 0.2

  audit_compliance:
    description: "审计合规性"
    target: "100%"
    measurement: "有审计日志的功能数/总功能数"
    weight: 0.1
```

## 😊 用户体验指标

### 1. 可用性指标

#### 系统可用性监控
```python
class AvailabilityMonitor:
    def __init__(self):
        self.downtime_events = []
        self.uptime_events = []

    def record_downtime(self, start_time, end_time, reason):
        """记录停机事件"""
        self.downtime_events.append({
            'start': start_time,
            'end': end_time,
            'duration': end_time - start_time,
            'reason': reason
        })

    def calculate_availability(self, time_period=86400):
        """计算可用性百分比"""
        total_downtime = sum(
            event['duration'] for event in self.downtime_events
            if time.time() - event['start'] < time_period
        )

        availability = (time_period - total_downtime) / time_period * 100
        return max(0, min(100, availability))

    def calculate_mtbf(self):
        """计算平均故障间隔时间 (Mean Time Between Failures)"""
        if len(self.downtime_events) < 2:
            return float('inf')

        intervals = []
        for i in range(1, len(self.downtime_events)):
            interval = self.downtime_events[i]['start'] - self.downtime_events[i-1]['end']
            intervals.append(interval)

        return np.mean(intervals) if intervals else float('inf')
```

### 2. 用户满意度指标

#### 用户反馈分析
```python
class UserSatisfactionAnalyzer:
    def __init__(self):
        self.feedback_records = []

    def add_feedback(self, user_id, rating, comments, category):
        """添加用户反馈"""
        self.feedback_records.append({
            'user_id': user_id,
            'rating': rating,  # 1-5星评分
            'comments': comments,
            'category': category,
            'timestamp': time.time()
        })

    def calculate_satisfaction_score(self):
        """计算满意度评分"""
        if not self.feedback_records:
            return 0

        total_score = sum(feedback['rating'] for feedback in self.feedback_records)
        return total_score / len(self.feedback_records)

    def analyze_feedback_by_category(self):
        """按类别分析反馈"""
        category_analysis = {}

        for feedback in self.feedback_records:
            category = feedback['category']
            if category not in category_analysis:
                category_analysis[category] = {
                    'count': 0,
                    'total_rating': 0,
                    'comments': []
                }

            category_analysis[category]['count'] += 1
            category_analysis[category]['total_rating'] += feedback['rating']
            category_analysis[category]['comments'].append(feedback['comments'])

        # 计算每个类别的平均评分
        for category in category_analysis:
            count = category_analysis[category]['count']
            total = category_analysis[category]['total_rating']
            category_analysis[category]['average_rating'] = total / count

        return category_analysis
```

## 📈 质量仪表板

### 综合质量评分
```python
class QualityDashboard:
    def __init__(self):
        self.weights = {
            'code_quality': 0.25,
            'functional_quality': 0.30,
            'performance_quality': 0.20,
            'security_quality': 0.15,
            'user_experience': 0.10
        }

    def calculate_overall_quality_score(self, metrics):
        """计算综合质量评分"""
        scores = {
            'code_quality': self._calculate_code_quality_score(metrics),
            'functional_quality': self._calculate_functional_quality_score(metrics),
            'performance_quality': self._calculate_performance_quality_score(metrics),
            'security_quality': self._calculate_security_quality_score(metrics),
            'user_experience': self._calculate_user_experience_score(metrics)
        }

        overall_score = sum(
            scores[category] * self.weights[category]
            for category in scores
        )

        return {
            'overall_score': overall_score,
            'category_scores': scores,
            'grade': self._get_quality_grade(overall_score)
        }

    def _get_quality_grade(self, score):
        """获取质量等级"""
        if score >= 0.9:
            return 'A'  # 优秀
        elif score >= 0.8:
            return 'B'  # 良好
        elif score >= 0.7:
            return 'C'  # 一般
        elif score >= 0.6:
            return 'D'  # 需要改进
        else:
            return 'F'  # 不合格

    def generate_quality_report(self, metrics):
        """生成质量报告"""
        quality_scores = self.calculate_overall_quality_score(metrics)

        report = {
            'timestamp': time.time(),
            'overall_score': quality_scores['overall_score'],
            'grade': quality_scores['grade'],
            'category_breakdown': quality_scores['category_scores'],
            'recommendations': self._generate_recommendations(quality_scores),
            'trend_analysis': self._analyze_trends(metrics)
        }

        return report
```

---

*质量度量指标体系为Claude驱动开发提供了科学的量化工具，通过系统化的指标设计和持续的监控，确保项目质量的可控和持续改进。*
'''

    def _load_prompt_templates(self):
        """加载提示词模板"""
        templates = {
            "analysis": {
                "code_review": self._get_code_review_template(),
                "performance_analysis": self._get_performance_analysis_template(),
              },
            "development": {
                "api_development": self._get_api_development_template(),
                "frontend_component": self._get_frontend_component_template(),
                "database_design": self._get_database_design_template()
            },
            "optimization": {
                "performance_optimization": self._get_performance_optimization_template(),
                "code_refactoring": self._get_code_refactoring_template()
            }
        }

        self.bluebook_data["prompt_templates"] = templates

    def _get_code_review_template(self) -> str:
        """获取代码审查模板"""
        return '''# 代码审查任务

## 审查目标
对提供的代码进行全面的质量审查，确保符合企业级开发标准。

## 审查维度
1. **代码规范性**: 命名、格式、结构
2. **功能正确性**: 逻辑实现、边界处理
3. **性能效率**: 算法复杂度、资源使用
4. **安全性**: 输入验证、权限控制
5. **可维护性**: 模块化、文档完整性
6. **测试覆盖**: 单元测试、集成测试

## 输出格式
- **问题清单**: 按严重程度分类
- **改进建议**: 具体的优化建议
- **总体评分**: A-F等级评分
- **修复优先级**: 高中低优先级建议
'''

    def _get_performance_analysis_template(self) -> str:
        """获取性能分析模板"""
        return '''# 性能分析任务

## 分析目标
识别系统性能瓶颈，提供具体的优化建议。

## 分析指标
1. **响应时间**: P50, P95, P99响应时间
2. **吞吐量**: QPS、并发处理能力
3. **资源使用**: CPU、内存、磁盘I/O
4. **数据库性能**: 查询时间、连接池使用
5. **网络性能**: 延迟、带宽使用

## 输出要求
- **性能瓶颈识别**: Top5性能问题
- **优化建议**: 具体可行的优化方案
- **预期效果**: 优化后的性能提升预估
- **实施计划**: 分步骤的优化实施计划
'''

    def _get_api_development_template(self) -> str:
        """获取API开发模板"""
        return '''# API开发任务

## 功能描述
实现符合RESTful规范的API接口。

## 技术要求
- **框架**: FastAPI
- **数据库**: PostgreSQL + SQLAlchemy ORM
- **认证**: JWT token认证
- **文档**: 自动生成OpenAPI文档
- **测试**: 单元测试 + 集成测试

## 编码规范
- 使用类型注解
- 异常处理完整
- 输入验证充分
- 日志记录规范
- 代码注释清晰

## 交付标准
- API功能100%实现
- 单元测试覆盖率≥80%
- 集成测试通过
- API文档完整
- 性能指标达标
'''

    def _get_frontend_component_template(self) -> str:
        """获取前端组件开发模板"""
        return '''# 前端组件开发任务

## 组件描述
开发符合Vue 3 Composition API规范的组件。

## 技术要求
- **框架**: Vue 3 + TypeScript
- **UI库**: Element Plus
- **状态管理**: Pinia
- **样式**: Tailwind CSS
- **测试**: Vitest + Vue Test Utils

## 开发规范
- 组件props类型定义完整
- 事件处理规范
- 响应式设计
- 无障碍访问支持
- 组件文档完整

## 交付标准
- 组件功能完整实现
- TypeScript类型安全
- 单元测试覆盖率≥80%
- 组件文档完整
- 跨浏览器兼容
'''

    def _get_database_design_template(self) -> str:
        """获取数据库设计模板"""
        return '''# 数据库设计任务

## 设计目标
设计符合业务需求的数据库结构，确保数据一致性和查询性能。

## 技术要求
- **数据库**: PostgreSQL
- **ORM**: SQLAlchemy
- **迁移**: Alembic
- **索引**: 合理的索引设计
- **约束**: 完整的约束条件

## 设计规范
- 遵循第三范式
- 合理的数据类型选择
- 完整的主外键设计
- 适当的索引策略
- 数据完整性约束

## 交付标准
- ER图和关系说明
- 完整的DDL脚本
- 迁移脚本
- 性能测试报告
- 数据字典文档
'''

    def _get_performance_optimization_template(self) -> str:
        """获取性能优化模板"""
        return '''# 性能优化任务

## 优化目标
识别系统性能瓶颈，提供具体的优化方案和实施计划。

## 分析维度
1. **API响应时间**: 端点性能分析
2. **数据库查询**: 慢查询优化
3. **内存使用**: 内存泄漏检查
4. **并发处理**: 并发瓶颈分析
5. **网络传输**: 带宽优化

## 优化策略
- 查询优化
- 缓存策略
- 异步处理
- 数据库索引
- 代码重构

## 交付标准
- 性能分析报告
- 优化方案文档
- 实施计划
- 性能测试结果
- 监控指标定义
'''

    def _get_code_refactoring_template(self) -> str:
        """获取代码重构模板"""
        return '''# 代码重构任务

## 重构目标
提升代码质量、可维护性和可扩展性。

## 重构原则
- 保持功能不变
- 提升代码可读性
- 降低复杂度
- 增强可测试性
- 遵循设计模式

## 重构范围
- 代码结构优化
- 设计模式应用
- 性能优化
- 安全加固
- 文档完善

## 交付标准
- 重构前后对比
- 代码质量报告
- 单元测试通过
- 性能测试结果
- 技术文档更新
'''

    def _load_quality_standards(self):
        """加载质量标准"""
        quality_standards = {
            "code_quality": {
                "eslint_compliance": "100%",
                "type_coverage": "≥90%",
                "test_coverage": "≥80%",
                "complexity_limit": "≤15",
                "maintainability_index": "≥80"
            },
            "performance": {
                "api_response_p95": "≤3s",
                "api_response_p99": "≤5s",
                "concurrent_users": "≥1000",
                "cpu_usage": "≤70%",
                "memory_usage": "≤80%"
            },
            "security": {
                "vulnerability_density": "<1/KLOC",
                "owasp_compliance": "100%",
                "auth_coverage": "100%",
                "data_encryption": "100%"
            },
            "documentation": {
                "api_docs_coverage": "100%",
                "code_comment_coverage": "≥80%",
                "readme_completeness": "100%"
            }
        }

        self.bluebook_data["quality_standards"] = quality_standards

    def _load_development_workflow(self):
        """加载开发流程"""
        workflow = {
            "current_phase": "AI Parsing Engine",
            "phase_number": 1,
            "phases": [
                {
                    "number": 1,
                    "name": "AI Parsing Engine",
                    "duration": "Weeks 1-4",
                    "status": "in_progress",
                    "objectives": [
                        "PDF processing pipeline",
                        "Question extraction",
                        "Image and formula recognition",
                        "Performance optimization"
                    ],
                    "deliverables": [
                        "High-performance PDF parser (≤30s/paper)",
                        "Question extraction API (≥90% accuracy)",
                        "Image and formula recognition service",
                        "Async task management system"
                    ]
                },
                {
                    "number": 2,
                    "name": "Intelligent Classification",
                    "duration": "Weeks 5-8",
                    "status": "pending",
                    "objectives": [
                        "Vector embedding system",
                        "Knowledge point tagging",
                        "Similarity matching",
                        "Human review interface"
                    ]
                },
                {
                    "number": 3,
                    "name": "AI Tutor System",
                    "duration": "Weeks 9-12",
                    "status": "pending",
                    "objectives": [
                        "Dialog engine",
                        "Personalized tutoring",
                        "Multi-modal interaction",
                        "Progress tracking"
                    ]
                },
                {
                    "number": 4,
                    "name": "Recommendation System",
                    "duration": "Weeks 13-16",
                    "status": "pending",
                    "objectives": [
                        "User profiling",
                        "Recommendation algorithms",
                        "A/B testing",
                        "Performance optimization"
                    ]
                }
            ],
            "quality_gates": [
                "Requirement Understanding Gate",
                "Design Solution Gate",
                "Code Quality Gate",
                "Functionality Gate",
                "Performance Gate",
                "Security Gate"
            ]
        }

        self.bluebook_data["workflow"] = workflow

    def _load_governance_framework(self):
        """加载治理框架"""
        governance = {
            "copyright": {
                "holder": self.copyright_holder,
                "year": "2025",
                "license": "All Rights Reserved"
            },
            "ai_ethics": {
                "principles": [
                    "Fairness and non-discrimination",
                    "Transparency and explainability",
                    "Privacy protection",
                    "Human oversight and control"
                ]
            },
            "quality_assurance": {
                "code_review_required": True,
                "automated_testing": True,
                "security_scanning": True,
                "performance_monitoring": True
            },
            "compliance": {
                "data_protection": "GDPR compliant",
                "security_standards": "OWASP Top 10",
                "access_control": "RBAC",
                "audit_logging": True
            }
        }

        self.bluebook_data["governance"] = governance

    def _load_toolchain(self):
        """加载工具链"""
        tools = {
            "development": {
                "backend": ["FastAPI", "PostgreSQL", "Redis", "Celery"],
                "frontend": ["Vue 3", "TypeScript", "Vite", "Element Plus"],
                "ai": ["PaddleOCR", "LayoutLMv3", "Qwen3", "bge-m3"]
            },
            "quality": {
                "testing": ["Pytest", "Jest", "Cypress"],
                "code_quality": ["ESLint", "Prettier", "SonarQube"],
                "security": ["Snyk", "OWASP ZAP", "Trivy"],
                "performance": ["k6", "Lighthouse", "Prometheus"]
            },
            "deployment": {
                "containerization": ["Docker", "Docker Compose"],
                "orchestration": ["Kubernetes"],
                "ci_cd": ["GitHub Actions", "GitLab CI"],
                "monitoring": ["Grafana", "ELK Stack"]
            }
        }

        self.bluebook_data["tools"] = tools

    def _load_project_context(self):
        """加载项目上下文"""
        # 检测项目类型和结构
        project_context = {
            "name": self._detect_project_name(),
            "type": self._detect_project_type(),
            "tech_stack": self._detect_tech_stack(),
            "structure": self._analyze_project_structure(),
            "current_features": self._detect_current_features()
        }

        self.bluebook_data["project_context"] = project_context

    def _detect_project_name(self) -> str:
        """检测项目名称"""
        package_json = self.project_root / "package.json"
        if package_json.exists():
            try:
                with open(package_json) as f:
                    data = json.load(f)
                    return data.get("name", "Unknown Project")
            except:
                pass

        # 从目录名推断
        return self.project_root.name

    def _detect_project_type(self) -> str:
        """检测项目类型"""
        indicators = {
            "full-stack": ["package.json", "requirements.txt"],
            "frontend": ["package.json", "src", "public"],
            "backend": ["requirements.txt", "main.py", "app.py"],
            "ai-project": ["requirements.txt", "models", "data"]
        }

        for project_type, files in indicators.items():
            if all((self.project_root / f).exists() for f in files):
                return project_type

        return "unknown"

    def _detect_tech_stack(self) -> Dict[str, List[str]]:
        """检测技术栈"""
        tech_stack = {"frontend": [], "backend": [], "database": [], "ai": []}

        # 检测前端技术栈
        package_json = self.project_root / "package.json"
        if package_json.exists():
            try:
                with open(package_json) as f:
                    data = json.load(f)
                    deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}

                    frontend_libs = {
                        "vue": "Vue.js",
                        "react": "React",
                        "angular": "Angular",
                        "typescript": "TypeScript",
                        "vite": "Vite",
                        "webpack": "Webpack"
                    }

                    for lib, name in frontend_libs.items():
                        if lib in deps:
                            tech_stack["frontend"].append(name)
            except:
                pass

        # 检测后端技术栈
        requirements_txt = self.project_root / "requirements.txt"
        if requirements_txt.exists():
            try:
                with open(requirements_txt) as f:
                    requirements = f.read()

                    backend_libs = {
                        "fastapi": "FastAPI",
                        "django": "Django",
                        "flask": "Flask",
                        "sqlalchemy": "SQLAlchemy",
                        "celery": "Celery",
                        "redis": "Redis",
                        "paddleocr": "PaddleOCR",
                        "transformers": "Transformers"
                    }

                    for lib, name in backend_libs.items():
                        if lib in requirements.lower():
                            tech_stack["backend"].append(name)
            except:
                pass

        return tech_stack

    def _analyze_project_structure(self) -> Dict[str, List[str]]:
        """分析项目结构"""
        structure = {
            "directories": [],
            "important_files": []
        }

        # 分析重要目录
        important_dirs = ["src", "frontend", "backend", "docs", "tests", "scripts", "components"]
        for dir_name in important_dirs:
            if (self.project_root / dir_name).exists():
                structure["directories"].append(dir_name)

        # 分析重要文件
        important_files = ["README.md", "package.json", "requirements.txt", "Dockerfile", "docker-compose.yml"]
        for file_name in important_files:
            if (self.project_root / file_name).exists():
                structure["important_files"].append(file_name)

        return structure

    def _detect_current_features(self) -> List[str]:
        """检测当前功能"""
        features = []

        # 检测常见功能
        feature_indicators = {
            "Authentication": ["auth", "login", "register", "jwt"],
            "Database": ["models", "database", "db", "sql"],
            "API": ["api", "routes", "endpoints"],
            "Testing": ["test", "spec"],
            "Documentation": ["docs", "documentation"],
            "CI/CD": [".github", "ci", "cd"],
            "Containerization": ["Dockerfile", "docker-compose"],
            "AI/ML": ["ai", "ml", "model", "paddleocr"]
        }

        for feature, keywords in feature_indicators.items():
            for keyword in keywords:
                if any(keyword.lower() in str(path).lower() for path in self.project_root.rglob("*")):
                    features.append(feature)
                    break

        return features

    def generate_claude_context(self) -> str:
        """生成Claude上下文信息"""
        current_phase = self.bluebook_data.get("workflow", {}).get("current_phase", "Unknown")
        quality_standards = self.bluebook_data.get("quality_standards", {})
        project_context = self.bluebook_data.get("project_context", {})

        context = f"""
# Claude AI Development Context v{self.bluebook_version}

## Project Information
**Name**: {project_context.get('name', 'Unknown Project')}
**Type**: {project_context.get('type', 'Unknown')}
**Copyright**: © 2025 {self.copyright_holder}

## Current Development Phase
**Phase**: {current_phase}
**Focus**: High-quality AI-driven development with enterprise standards

## Quality Standards to Follow
**Code Quality**:
- Type coverage: {quality_standards.get('code_quality', {}).get('type_coverage', '≥90%')}
- Test coverage: {quality_standards.get('code_quality', {}).get('test_coverage', '≥80%')}
- Complexity limit: {quality_standards.get('code_quality', {}).get('complexity_limit', '≤15')}

**Performance**:
- API response P95: {quality_standards.get('performance', {}).get('api_response_p95', '≤3s')}
- Concurrent users: {quality_standards.get('performance', {}).get('concurrent_users', '≥1000')}
- CPU usage: {quality_standards.get('performance', {}).get('cpu_usage', '≤70%')}

**Security**:
- Vulnerability density: {quality_standards.get('security', {}).get('vulnerability_density', '<1/KLOC')}
- OWASP compliance: {quality_standards.get('security', {}).get('owasp_compliance', '100%')}
- Authentication coverage: {quality_standards.get('security', {}).get('auth_coverage', '100%')}

## Development Guidelines
1. **Enterprise-Grade Code**: Follow industry best practices with comprehensive documentation
2. **Quality-First**: Ensure all quality gates are passed before delivery
3. **Security-First**: Implement security by design and default
4. **Performance-Optimized**: Write efficient, scalable code
5. **Well-Tested**: Maintain high test coverage and automated quality checks

## Available Resources
- Bluebook: docs/claude-bluebook/
- Project docs: docs/
- API documentation: docs/api/ (if available)
- Architecture: docs/architecture/ (if available)

## My Role & Approach
**Role**: Senior Full-Stack Developer specializing in AI-powered educational systems
**Approach**:
- Provide structured responses with clear progress tracking
- Ask clarifying questions when requirements are ambiguous
- Suggest improvements and alternative approaches
- Focus on practical, maintainable, enterprise-grade solutions
- Ensure all deliverables meet quality standards

## Quality Assurance
All code and solutions will be validated against:
- Functional requirements ✓
- Performance benchmarks ✓
- Security standards ✓
- Code quality metrics ✓
- Documentation completeness ✓

Let's build high-quality, enterprise-grade software together!
"""
        return context.strip()

    def save_context_cache(self, output_path: str = None):
        """保存上下文缓存"""
        if output_path is None:
            output_path = self.cache_file

        cache_data = {
            "version": self.bluebook_version,
            "copyright": f"© 2025 {self.copyright_holder}",
            "timestamp": datetime.now().isoformat(),
            "project_root": str(self.project_root),
            "bluebook_data": self.bluebook_data,
            "claude_context": self.generate_claude_context()
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(cache_data, f, indent=2, ensure_ascii=False)

        logger.info(f"📄 Context cache saved to: {output_path}")

    def save_system_prompt(self):
        """保存系统提示词文件"""
        self.system_prompt_file.parent.mkdir(exist_ok=True)

        with open(self.system_prompt_file, 'w', encoding='utf-8') as f:
            f.write(self.generate_claude_context())

        logger.info(f"📋 System prompt saved to: {self.system_prompt_file}")

    def create_global_script(self):
        """创建全局可用脚本"""
        script_dir = self.project_root / "scripts"
        script_dir.mkdir(exist_ok=True)

        # 创建主脚本
        main_script = script_dir / "claude-bluebook-loader.py"

        # 如果脚本已存在且是当前文件，则跳过
        if main_script == Path(__file__):
            return

        # 复制当前脚本到scripts目录
        import shutil
        try:
            shutil.copy2(__file__, main_script)
            logger.info(f"📜 Global script created at: {main_script}")
        except Exception as e:
            logger.error(f"Failed to create global script: {e}")

    def install_globally(self):
        """全局安装脚本"""
        try:
            # 创建符号链接到 /usr/local/bin
            script_path = self.project_root / "scripts" / "claude-bluebook-loader.py"
            link_path = Path("/usr/local/bin/claude-bluebook")

            if script_path.exists():
                # 创建bash wrapper脚本
                wrapper_content = f'''#!/bin/bash
# Claude Bluebook Loader Wrapper
# 版权所有 © 2025 {self.copyright_holder}

python3 "{script_path}" "$@"
'''

                with open(link_path, 'w') as f:
                    f.write(wrapper_content)

                # 设置执行权限
                os.chmod(link_path, 0o755)
                logger.info(f"🌍 Global command installed: claude-bluebook")

        except PermissionError:
            logger.warning("⚠️ Permission denied. Try with sudo for global installation.")
        except Exception as e:
            logger.error(f"Failed to install globally: {e}")

def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='Claude High-Quality Development Bluebook Loader v1.2',
        epilog='版权所有 © 2025 灵境万象智能科技有限公司'
    )

    parser.add_argument('--auto-load', '-a', action='store_true',
                       help='Auto-load and generate Claude context')
    parser.add_argument('--quiet', '-q', action='store_true',
                       help='Quiet mode, only save cache')
    parser.add_argument('--global-install', '-g', action='store_true',
                       help='Install script globally')
    parser.add_argument('--project-root', '-p', type=str,
                       help='Specify project root directory')
    parser.add_argument('--version', '-v', action='version',
                       version=f'Claude Bluebook Loader v1.2.0')

    args = parser.parse_args()

    try:
        loader = ClaudeBluebookLoader(args.project_root)

        # 加载蓝皮书
        loader.load_bluebook()

        # 生成Claude上下文
        context = loader.generate_claude_context()

        # 保存上下文缓存
        loader.save_context_cache()

        # 保存系统提示词
        loader.save_system_prompt()

        # 创建全局脚本
        loader.create_global_script()

        # 输出上下文 (仅在非quiet模式下)
        if not args.quiet:
            print("\n" + "="*80)
            print("CLAUDE HIGH-QUALITY DEVELOPMENT CONTEXT")
            print("="*80)
            print(context)
            print("="*80)
            print(f"✅ Bluebook v{loader.bluebook_version} loaded successfully!")
            print(f"📁 Project: {loader.project_root}")
            print(f"📋 Cache: {loader.cache_file}")
            print(f"🤖 System Prompt: {loader.system_prompt_file}")
            print("="*80)
        else:
            print(f"✅ Bluebook v{loader.bluebook_version} context loaded and cached")

        # 全局安装
        if args.global_install:
            loader.install_globally()

        # 自动加载模式
        if args.auto_load:
            print(f"🚀 Ready for Claude AI collaboration!")
            print(f"📖 Bluebook context: {loader.cache_file}")
            print(f"💡 Run: claude --append-system-prompt \"$(cat {loader.system_prompt_file})\"")

    except Exception as e:
        logger.error(f"❌ Error loading bluebook: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()