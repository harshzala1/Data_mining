using Microsoft.AspNetCore.Mvc;
using System.Collections.Generic;
using System.Linq;

public class StudentController : Controller
{
    static List<Student> students = new List<Student>();

    // READ
    public IActionResult Index()
    {
        return View(students);
    }

    // CREATE: Show form
    [HttpGet]
    public IActionResult Create()
    {
        return View();
    }

    // CREATE: Save data
    [HttpPost]
    public IActionResult Create(Student student)
    {
        students.Add(student);
        return RedirectToAction("Index");
    }

    // UPDATE: Show form
    [HttpGet]
    public IActionResult Edit(int id)
    {
        var s = students.FirstOrDefault(x => x.Id == id);

        if (s == null)
            return NotFound();

        return View(s);
    }

    // UPDATE: Save data
    [HttpPost]
    public IActionResult Edit(int id, Student student)
    {
        var s = students.FirstOrDefault(x => x.Id == id);

        if (s == null)
            return NotFound();

        s.Name = student.Name;
        return RedirectToAction("Index");
    }

    // DELETE
    [HttpPost]
    public IActionResult Delete(int id)
    {
        var s = students.FirstOrDefault(x => x.Id == id);

        if (s == null)
            return NotFound();

        students.Remove(s);
        return RedirectToAction("Index");
    }
}

public class Student
{
    public int Id { get; set; }
    public string Name { get; set; } = "";
}
