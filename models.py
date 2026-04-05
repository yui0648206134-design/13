{% extends "base.html" %}

{% block content %}
<h2 style="color: blueviolet;" class="text-center">ยินดีต้อนรับเข้าสู่ประชากร</h2>

<div class="mb-3 justify-content-end">
    <div class="col-md-4" style="display:flex">
        <form action="" method="GET" style="display:flex">
            <input class="form-control me-2" type="Search" name="q" placeholder="ค้นหาชื่อประชากร..." aria-label="Search" value="{{ request.GET.q }}">
            <button class="btn btn-outline-primary me-2" type="submit">ค้น</button>
            <a href="/" class="btn btn-outline-secondary">ดูทั้งหมด</a>
        </form>
    </div>
</div>

<table class="table table-hover table-bordered text-center">
    <thead class="table-light">
        <tr>
            <th>รหัสประชากร</th>
            <th>ชื่อประชากร</th>
            <th>อายุ</th>
            <th>วันที่เพิ่มข้อมูล</th>
            <th>แก้ไข</th>
            <th>ลบ</th>
        </tr>
    </thead>
    <tbody>
        {% for person in all_person %}
        <tr>
            <td>{{ person.id }}</td>
            <td>{{ person.name }}</td>
            <td>{{ person.age }}</td>
            <td>{{ person.date }}</td>
            <td><a href="#" class="btn btn-warning btn-sm" style="background-color: #d81b60; color:white;">แก้ไข</a></td>
            <td><a href="#" class="btn btn-danger btn-sm" style="background-color: #ff9800;">ลบ</a></td>
        </tr>
        {% empty %}
        <tr>
            <td colspan="6" class="text-center text-muted">ไม่พบข้อมูลที่ค้นหา</td>
        </tr>
        {% endfor %}
    </tbody>
</table>
{% endblock %}
