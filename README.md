# 车帮主官网

## 项目简介

车帮主官网是一个展示产品功能、提供下载服务、建立用户联系的企业官网。采用蓝色科技风设计，展示车帮主智能车联网服务的核心价值。

## 技术栈

- **前端**: HTML5 + CSS3 + JavaScript
- **后端**: Python Flask
- **数据库**: SQLite
- **设计风格**: 蓝色科技风

## 项目结构

```
车帮主官网/
├── backend/                 # 后端文件
│   ├── python/             # Python后端代码
│   │   └── app.py         # Flask主应用文件
│   ├── templates/         # HTML模板文件
│   │   ├── index.html     # 首页
│   │   ├── features.html  # 产品功能页
│   │   ├── download.html  # 下载中心页
│   │   └── contact.html   # 联系我们页
│   └── static/            # 静态资源
│       ├── css/           # 样式文件
│       │   └── style.css  # 主样式文件
│       ├── js/            # JavaScript文件
│       │   └── script.js  # 主脚本文件
│       └── images/        # 图片资源
│           └── logo.png   # 车帮主Logo
├── frontend/              # 前端文件（备用）
├── venv/                  # Python虚拟环境
├── start_server.sh       # 启动脚本
├── chebangzhu.db         # SQLite数据库文件
└── README.md             # 项目说明文档
```

## 核心功能

### 四大核心功能展示
1. **导航找车** - 车辆位置实时定位，助您找车无忧
2. **行驶轨迹** - 历史行程轨迹可回放查看
3. **防盗提醒** - 车辆启停后，手机实时接收车辆动态通知
4. **驾驶报告** - 驾驶行驶数据报告分析，安全用车守护每一天

### 网站功能
- 响应式设计，支持PC和移动端
- 联系表单提交功能
- 产品功能详细介绍
- 应用下载入口
- 在线客服入口
- **自定义Logo显示**

## Logo替换说明

✅ **Logo已成功替换**
- 原文件位置：`frontend/images/LOGO.png`
- 新文件位置：`backend/static/images/logo.png`
- 所有页面已更新使用新的logo图片
- 导航栏和页脚都显示您的自定义logo

## 安装和运行

### 环境要求
- Python 3.7+
- 现代浏览器（Chrome、Firefox、Safari、Edge）

### 快速启动

1. **使用启动脚本（推荐）**
   ```bash
   ./start_server.sh
   ```

2. **手动启动**
   ```bash
   # 激活虚拟环境
   source venv/bin/activate
   
   # 启动服务器
   python backend/python/app.py
   ```

3. **访问网站**
   - 打开浏览器访问: http://localhost:8080
   - 首页: http://localhost:8080/
   - 产品功能: http://localhost:8080/features
   - 下载中心: http://localhost:8080/download
   - 联系我们: http://localhost:8080/contact

## 设计特色

### 蓝色科技风配色
- 主蓝色: #1E3A8A（深蓝）
- 辅助蓝色: #3B82F6（中蓝）
- 浅蓝色: #DBEAFE（浅蓝）
- 科技蓝: #0EA5E9（科技蓝）

### 设计元素
- 科技感渐变背景
- 圆角卡片设计
- 响应式布局
- 动画效果
- **自定义Logo显示**

## API接口

### 联系表单提交
- **URL**: `/api/contact`
- **方法**: POST
- **参数**:
  ```json
  {
    "name": "用户姓名",
    "email": "用户邮箱",
    "phone": "联系电话",
    "company": "公司名称",
    "message": "留言内容"
  }
  ```

### 获取联系记录
- **URL**: `/api/contacts`
- **方法**: GET
- **返回**: 联系记录列表

## 数据库结构

### contacts表
- `id`: 主键
- `name`: 姓名
- `email`: 邮箱
- `phone`: 电话
- `company`: 公司
- `message`: 留言
- `created_at`: 创建时间

## 浏览器兼容性

- Chrome 60+
- Firefox 55+
- Safari 12+
- Edge 79+

## 开发说明

### 修改样式
编辑 `backend/static/css/style.css` 文件

### 修改功能
编辑 `backend/static/js/script.js` 文件

### 修改页面
编辑 `backend/templates/` 目录下的HTML文件

### 修改后端
编辑 `backend/python/app.py` 文件

### 更换Logo
1. 将新的logo文件命名为 `logo.png`
2. 替换 `backend/static/images/logo.png` 文件
3. 重启服务器即可生效

## 部署说明

1. 将项目文件上传到服务器
2. 安装Python 3.7+
3. 创建虚拟环境并安装依赖
4. 运行Flask应用
5. 配置反向代理（如Nginx）

## 联系信息

- 客服热线: 18924643715
- 邮箱: service@chebangzhu.com
- 地址: 广东省深圳市南山区高新南七道国家工程实验室大楼 A 座 1301

## 版权信息

© 2024 车帮主. 保留所有权利.

---

**车帮主 - 有车帮主，车更安全**
