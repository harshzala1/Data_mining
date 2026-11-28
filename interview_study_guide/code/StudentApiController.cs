using Microsoft.AspNetCore.Mvc;
using System.Collections.Generic;
using System.Linq;

[ApiController]
[Route("api/[controller]")]
public class StudentApiController : ControllerBase
{
    static List<Student> students = new List<Student>();

    // READ
    [HttpGet]
    public IActionResult Get()
    {
        return Ok(students);
    }

    // CREATE
    [HttpPost]
    public IActionResult Create(Student student)
    {
        students.Add(student);
        return Ok(student);
    }

    // UPDATE
    [HttpPut("{id}")]
    public IActionResult Update(int id, Student student)
    {
        var s = students.FirstOrDefault(x => x.Id == id);

        if (s == null)
            return NotFound();

        s.Name = student.Name;

        return Ok(s);
    }

    // DELETE
    [HttpDelete("{id}")]
    public IActionResult Delete(int id)
    {
        var s = students.FirstOrDefault(x => x.Id == id);

        if (s == null)
            return NotFound();

        students.Remove(s);

        return Ok();
    }
}

public class Student
{
    public int Id { get; set; }
    public string Name { get; set; } = "";
}
