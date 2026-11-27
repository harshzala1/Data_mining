# Chapter 3: Object-Oriented Programming

Object-oriented programming (OOP) organises a program as a set of objects that hold state and expose behaviour. Java, C# and most enterprise languages use it. Interviewers ask about OOP in two ways: definitions (the four pillars, overloading vs overriding) and design (when to use an interface, when to compose instead of inherit). This chapter covers both.

## 3.1 Classes, objects and constructors

A **class** is a blueprint: it declares fields (state) and methods (behaviour). An **object** is an instance of a class created at runtime with `new`. Each object has its own copy of instance fields.

A **constructor** is a special method with the class name and no return type. It initialises a new object. If you write no constructor, the compiler supplies a default no-argument constructor. Constructors can be chained with `this(...)` (same class) or `super(...)` (parent class), and that call must be the first statement.

```java
class Account {
    private final String id;
    private double balance;

    Account(String id) {            // primary constructor
        this(id, 0.0);              // constructor chaining
    }

    Account(String id, double openingBalance) {
        this.id = id;
        this.balance = openingBalance;
    }
}
```

## 3.2 The four pillars

| Pillar | Idea | Example |
|---|---|---|
| **Encapsulation** | Hide internal state behind controlled methods | A `BankAccount` with a private `balance` and a `withdraw()` method that rejects overdrafts |
| **Abstraction** | Expose what an object does, hide how it does it | A `PaymentGateway` interface; callers do not know whether the implementation uses UPI or cards |
| **Inheritance** | A subclass reuses and extends a superclass | `SavingsAccount extends BankAccount` |
| **Polymorphism** | One interface, many implementations, chosen at runtime or compile time | `Shape s = new Circle(); s.area();` calls the circle's method |

Encapsulation and abstraction are often confused. Encapsulation is about **protecting data** (access control); abstraction is about **simplifying the view** of a complex system.

## 3.3 Polymorphism and dynamic dispatch

Polymorphism comes in two forms:

- **Compile-time (static) polymorphism:** method overloading. The compiler chooses the method from the argument types.
- **Run-time (dynamic) polymorphism:** method overriding. The JVM chooses the implementation from the actual object type, a mechanism called dynamic dispatch.

```diagram Inheritance and polymorphism
*Shape (abstract): area() | draw() | describe()
v
Circle | Rectangle | Triangle (each overrides area() and draw())
v
Shape[] shapes: the loop calls shape.area() and the correct version runs for each element
```

## 3.4 Overloading vs overriding

| Aspect | Overloading | Overriding |
|---|---|---|
| Where | Same class (or subclass) | Subclass replaces a superclass method |
| Signature | Different parameter list | Same name and parameter list |
| Resolved | At compile time | At run time |
| Return type | May differ | Same, or a covariant subtype |
| Annotation | Optional | `@Override` recommended |

**Overriding rules:** the overriding method cannot be more restrictive in access (a `public` method cannot become `protected`); it cannot declare broader checked exceptions; `private`, `final` and `static` methods cannot be overridden in the usual sense. A `static` method with the same signature in a subclass **hides** the parent method, and the method called depends on the reference type, not the object.

## 3.5 Abstract classes vs interfaces

| Feature | Abstract class | Interface |
|---|---|---|
| Instantiation | Cannot instantiate | Cannot instantiate |
| Inheritance | A class extends one abstract class | A class implements many interfaces |
| Fields | Any type of field, including instance state | Only `public static final` constants |
| Constructors | Yes | No |
| Methods | Abstract and concrete, any access level | Abstract (implicitly public), `default`, `static`, `private` (Java 9+) |
| Use it for | "is-a" relationship with shared state | Capability or contract ("can-do") |

## 3.6 Composition over inheritance

Inheritance creates tight coupling: a subclass depends on the implementation details of its parent. Composition builds an object from other objects instead. A `Car` **has an** `Engine` rather than **is an** `Engine`. Composition can change behaviour at runtime (swap the engine strategy) and avoids deep hierarchies. The general rule is: inherit only when a true "is-a" relationship exists and the parent is designed for extension.

Relationships between classes are described with three terms:

- **Association:** objects know each other (a `Teacher` teaches a `Course`).
- **Aggregation:** a "has-a" relationship where the part can exist without the whole (a `Department` has `Teacher`s who outlive the department).
- **Composition:** a stronger "has-a" where the part's lifetime is controlled by the whole (a `House` owns its `Room`s).

```diagram Layered design with dependencies pointing inward
*Controller (HTTP) -> Service interface -> Service implementation -> Repository interface -> Database
```

> **Real-World Example:** An e-commerce checkout uses a `PaymentProcessor` interface. The development team implements `UpiPaymentProcessor`, `CardPaymentProcessor` and a test double. The checkout code depends only on the interface, so adding a new payment method does not change the checkout code. This is abstraction, polymorphism and the Open/Closed principle working together.

> **Common Mistake:** Creating a deep chain such as `Animal -> Mammal -> Dog -> Puppy` for code reuse alone. A change to `Animal` then breaks many classes. Use an interface and composition when behaviour is shared across unrelated classes.

> **Interview Tip:** For "abstract class or interface?", answer with a rule: "I use an interface to define a capability that unrelated classes can share, and an abstract class when subclasses share state and some code." Then give one example from each.

## 3.7 Design principles and patterns for freshers

- **SOLID:** Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion. You do not need to master them for fresher roles, but you should name them and give one example each.
- **Singleton:** one instance per application, created lazily and thread-safely (for example with an enum or the holder idiom).
- **Factory:** a method or class that creates objects without exposing the concrete class.
- **Builder:** constructs objects with many optional fields step by step, such as an HTTP request with optional headers and timeouts.
- **Strategy:** swap algorithms through an interface, such as different sorting or discount rules.

## 3.8 Interview questions: OOP

Q: What is object-oriented programming, and why is it useful?
A: OOP models a program as objects that combine data and the operations on that data. It is useful because it groups related state and behaviour, hides internal details, and lets you extend a system by adding classes rather than editing many existing ones.

Q: What are the four pillars of OOP?
A: Encapsulation (hiding state behind controlled access), abstraction (exposing essential behaviour and hiding implementation), inheritance (reusing and extending a parent class), and polymorphism (treating different objects through a common type).

Q: What is the difference between a class and an object?
A: A class is a template that defines fields and methods. An object is a concrete instance created from the class with `new`, with its own values for the instance fields. Many objects can be created from one class.

Q: What is a constructor, and what is constructor chaining?
A: A constructor initialises a new object and has the class name with no return type. Constructor chaining means one constructor calls another in the same class using `this(...)`, or the parent constructor using `super(...)`. The call must be the first statement.

Q: What is the difference between method overloading and method overriding?
A: Overloading defines several methods with the same name but different parameter lists in the same class; the compiler chooses one at compile time. Overriding redefines a superclass method with the same signature in a subclass; the JVM chooses the version at run time based on the object's actual type.

Q: Can a static method be overridden?
A: No. A static method in a subclass with the same signature hides the parent's method. Which method runs depends on the declared type of the reference, not on the object, so there is no dynamic dispatch for static methods.

Q: What is the difference between an abstract class and an interface?
A: An abstract class can have state (instance fields), constructors and concrete methods, and a class can extend only one. An interface defines a contract with no instance state, and a class can implement many. Since Java 8, interfaces can have default and static methods, which narrows the difference.

Q: What is the difference between abstraction and encapsulation?
A: Encapsulation protects data by hiding fields and exposing controlled methods. Abstraction hides complexity by presenting only the essential behaviour of an object. Encapsulation is implemented with access modifiers; abstraction is implemented with abstract classes and interfaces.

Q: What is polymorphism? Explain compile-time and run-time polymorphism.
A: Polymorphism lets one interface or base type represent many forms. Compile-time polymorphism is method overloading, resolved by the compiler. Run-time polymorphism is method overriding, resolved by dynamic dispatch, where the JVM calls the override that matches the object's real class.

Q: What does the `super` keyword do?
A: `super` refers to the parent class. You use `super.method()` to call the parent's version of an overridden method and `super(...)` to call a parent constructor. If you do not call a parent constructor explicitly, the compiler inserts a call to the no-argument one.

Q: What does the `this` keyword do?
A: `this` refers to the current object. It is used to distinguish instance fields from parameters with the same name (`this.name = name`), to pass the current object to another method, and to call another constructor in the same class.

Q: Does Java support multiple inheritance?
A: Not for classes: a class can extend only one class, which avoids the diamond problem where two parents define the same method. A class can implement multiple interfaces. Since Java 8, if two interfaces provide the same default method, the implementing class must override it to resolve the conflict.

Q: What is composition, and when would you prefer it over inheritance?
A: Composition builds a class from references to other objects and delegates work to them. Prefer it when the relationship is "has-a" or when you need to change behaviour at runtime. Inheritance is appropriate only for a true "is-a" relationship and a parent designed for extension.

Q: What are association, aggregation and composition?
A: All three describe links between objects. Association is a general relationship where objects use each other. Aggregation is "has-a" where the part can exist independently. Composition is a stronger "has-a" where the part's lifetime depends on the whole, such as a `Room` owned by a `House`.

Q: What are the rules for overriding a method?
A: The signature must match. The return type must be the same or a subtype (covariant return). The access level must be the same or wider. The overriding method cannot throw checked exceptions that the parent does not declare. `final`, `private` and `static` methods cannot be overridden in the normal sense.

Q: What is upcasting and downcasting?
A: Upcasting converts a subclass reference to a superclass type, such as `Animal a = new Dog();`, and is always safe and implicit. Downcasting converts a superclass reference back to a subclass, such as `Dog d = (Dog) a;`, and fails at run time with `ClassCastException` if the object is not a `Dog`. Check with `instanceof` first.

Q: What is the `Object` class, and which methods does it provide?
A: `Object` is the root of the Java class hierarchy; every class extends it implicitly. Its important methods are `equals`, `hashCode`, `toString`, `getClass`, and the thread-related `wait`, `notify` and `notifyAll`. `clone` and `finalize` also exist but are rarely used.

Q: How do you create an immutable class?
A: Declare the class `final` so it cannot be subclassed, make all fields `private final`, do not provide setters, initialise everything in the constructor, and make defensive copies of mutable inputs and outputs such as lists and dates. `String` and the wrapper classes follow this design.

Q: What are the five SOLID principles?
A: Single Responsibility (a class has one reason to change), Open/Closed (open for extension, closed for modification), Liskov Substitution (a subtype can replace its parent without breaking the program), Interface Segregation (clients should not depend on methods they do not use), and Dependency Inversion (depend on abstractions rather than concrete classes).

Q: How do you implement a thread-safe Singleton in Java?
A: The simplest robust version is an enum with one constant, `enum AppConfig { INSTANCE; }`. Another is the holder idiom: a private static nested class holds the instance and is loaded only when first accessed. Double-checked locking with a `volatile` field also works. Avoid a plain lazy `getInstance()` without synchronisation.

> **Key Takeaways**
> - Encapsulation protects data; abstraction hides complexity; inheritance reuses; polymorphism unifies types.
> - Overloading is compile-time; overriding is run-time dynamic dispatch. Static methods are hidden, not overridden.
> - Use interfaces for capabilities, abstract classes for shared state, and composition for flexible "has-a" relationships.
> - Name the SOLID principles and give one concrete example for each.
