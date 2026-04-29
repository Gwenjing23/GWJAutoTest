# 新成员快速开始（WorkBuddy 版）

> 5 分钟上手，开始编写自动化用例

---

## 🚀 3 步开始

### 第 1 步：打开项目（30 秒）

在 WorkBuddy 中打开项目目录：
```
c:\Users\zhang\WorkBuddy\20260325153437\app-automation\
```

---

### 第 2 步：检查环境（1 分钟）

在 WorkBuddy 终端运行：
```bash
scripts\check_env.bat
```

看到 ✅ 表示环境 OK，有 ❌ 按提示修复

---

### 第 3 步：运行示例（3 分钟）

**终端 1 - 启动 Appium：**
```bash
appium
```

**终端 2 - 运行测试：**
```bash
# 运行个人中心第一个用例
pytest modules/me/test_me.py::TestMePageEntry::test_001_click_me_tab -v
```

看到 `PASSED` = **环境就绪，可以开发了！**

---

## 📝 开始你的第一个模块

### 1. 创建分支

```bash
git checkout -b feature/你的模块名
```

### 2. 复制模板

```bash
cp -r modules/template modules/你的模块名
```

### 3. 修改模板文件

- `modules/你的模块名/xxx_page.py` - 页面对象
- `modules/你的模块名/test_xxx.py` - 测试用例

### 4. 运行你的用例

```bash
pytest modules/你的模块名/ -v
```

---

## 📚 必读文档

| 文档 | 什么时候看 |
|------|-----------|
| `README.md` | 现在 |
| `docs/02-快速开始.md` | 遇到问题时 |
| `docs/03-编写用例规范.md` | 开始写代码前 |
| `docs/04-常见问题.md` | 出错了 |

---

## 💡 常用命令

```bash
# 运行测试
pytest modules/me/ -v                    # 运行个人中心模块
pytest -m smoke -v                       # 运行冒烟测试
pytest -m p0 -v                          # 运行 P0 用例

# 生成报告
scripts\generate_report.bat

# 检查环境
scripts\check_env.bat
```

---

## ❓ 遇到问题？

1. 先看 `docs/04-常见问题.md`
2. 还不行就问负责人

---

**祝你开发顺利！**
