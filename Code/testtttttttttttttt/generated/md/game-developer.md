# Game Developer

**Track:** `game-developer`
**Type:** role
**Source stats:** 144 content boxes, 44 content edges, 5 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Client Side

Client side development in games refers to the code and systems that run on the player's machine, including rendering, input handling, audio, UI, and local game logic. It contrasts with server-side code in multiplayer games, which handles authoritative game s…

  - [Client Side Architecture](https://gabrielgambetta.com/client-server-game-architecture.html)

*No subtopics.*

## 2. Game Mathematics

Game mathematics covers the mathematical foundations used throughout game development, including linear algebra, geometry, calculus, and numerical methods. These concepts underpin every major system in a game engine, from physics simulation to rendering and A…

  - [Game Math](https://gamemath.com/book/intro.html)

- **Linear Algebra**
  - Linear algebra is the branch of mathematics dealing with vectors, matrices, and linear transformations. In game development it is used for nearly every spatial calculation, includ…
  - [Linear Algebra](https://en.wikipedia.org/wiki/Linear_algebra)
  - [Linear Algebra Full Course by Kimberly Brehm](https://youtube.com/playlist?list=PLl-gb0E4MII03hiCrZa7YqxUMEeEPmZqK&si=_r0WDwh94NKJbs_R)
- **Matrix**
  - A matrix is a rectangular array of numbers used to represent linear transformations in 2D and 3D space. In games, matrices are used to transform vertices from object space to worl…
  - [Matrix Algebra and Game Programming](https://www.gameludere.com/2019/12/21/matrix-algebra-and-game-programming/)
  - [Matrices in Game Development](https://dev.to/fkkarakurt/matrices-and-vectors-in-game-development-67h)
- **Linear Transformation**
  - A linear transformation is a mapping between vector spaces that preserves vector addition and scalar multiplication. In games, linear transformations include rotation, scaling, an…
  - [Linear Transformation](https://en.wikipedia.org/wiki/Linear_map)
- **Affine Space**
  - An affine space extends a vector space by adding points that represent positions rather than directions. The key distinction is that two points can be subtracted to produce a vect…
  - [Affine Space](https://en.wikipedia.org/wiki/Affine_space)
  - [Understanding Affine Space](https://brilliant.org/wiki/affine-spaces/)
- **Affine Transformation**
  - An affine transformation combines linear transformations like rotation and scaling with translation, mapping points from one coordinate space to another while preserving paralleli…
  - [Affine Transformation](https://www.gamedevs.org/uploads/affine-transformations.pdf)
  - [Understanding Affine Transformations](https://code.tutsplus.com/understanding-affine-transformations-with-matrix-mathematics--active-10884t)

## 3. Projection

Projection transforms 3D coordinates into 2D screen coordinates, discarding or encoding depth information. The two main types used in games are perspective projection, which produces the foreshortening effect of depth, and orthographic projection, which prese…

  - [Mesh Triangulation and Polyhedron](https://mathworld.wolfram.com/Projection.html)

- **Vector** `(layout)`
  - A vector is a mathematical object with both magnitude and direction, represented as an ordered list of numbers. In 3D game development, vectors are used to represent positions, ve…
  - [Practical Introduction to Vectors for Game Development](https://dev.to/marcbeaujean/practical-introduction-to-vectors-for-game-development-532f)
  - [Introduction to Vectors (By Sebastian Lague)](https://youtu.be/m7VY1T6f8Ak?feature=shared)
- **Geometry** `(layout)`
  - Geometry in game development covers the mathematical description of shapes, surfaces, and spatial relationships. Topics include point-line-plane tests, polygon representations, me…
  - [Game Geometry - Math is Fun](https://www.mathsisfun.com/geometry/index.html)
  - [Geometry and Primitives for Games](https://dev.to/fkkarakurt/geometry-and-primitives-in-game-development-1og)
- **Perspective** `(layout)`
  - Perspective projection simulates how objects appear smaller as they move farther from the camera, matching the behavior of real optical systems. It maps 3D points into 2D screen s…
  - [Perspective in Games](https://www.gamedeveloper.com/design/making-the-most-out-of-the-first-person-perspectives)
- **Orthogonal** `(layout)`
  - Orthographic projection maps 3D coordinates to 2D screen space without any depth-based scaling, so objects appear the same size regardless of their distance from the camera. It is…
  - [Orthogonal Projection](https://medium.com/retronator-magazine/game-developers-guide-to-graphical-projections-with-video-game-examples-part-1-introduction-aa3d051c137d)

## 4. Orientation

In the context of game development, **Orientation** refers to the aspect or direction in which an object is pointed in a 3D space. To determine an object's orientation in 3D space, we typically use three angles namely: pitch, yaw, and roll collectively known…

  - [Orientation of Character](https://medium.com/@dev.szabo.endre/a-bit-e-of-game-dev-math-01-character-movement-with-vectors-effc862a1e4f)
  - [Vector Maths for Game Developers](https://www.gamedeveloper.com/programming/vector-maths-for-game-dev-beginners)

- **Quaternion** `(layout)`
  - A quaternion is a four-component number system used to represent 3D rotations. Quaternions avoid gimbal lock, interpolate smoothly using SLERP, and are more numerically stable tha…
  - [Understanding Quaternions](https://www.3dgep.com/understanding-quaternions/)
  - [Unity docs - Quaternions](https://docs.unity3d.com/ScriptReference/Quaternion.html)
  - [Quaternions and 3d rotation,explained interactively](https://youtu.be/zjMuIxRvygQ?si=ANmFr5k8JMUzBCUC)
- **Euler Angle** `(layout)`
  - Euler angles represent a 3D rotation as three sequential rotations around the coordinate axes, typically labeled pitch, yaw, and roll. They are intuitive for humans to read and au…
  - [Euler Angle in Game Development](https://www.gameludere.com/2020/03/12/euler-angles-hamilton-quaternions-and-video-games/)

## 5. Curve

A `curve` in game development is a mathematical tool for creating smooth lines or paths, used in areas like animation, 3D modeling, UI design, and level layouts. Curves simplify complex shapes and movements, enabling more natural results compared to linear ap…

  - [Curves](https://en.wikipedia.org/wiki/Curve)
  - [Basics of Curves](https://byjus.com/maths/curve/)

- **Spline** `(layout)`
  - A spline is a piecewise polynomial curve defined by multiple segments that connect smoothly at their joining points. In games, splines are used to define camera paths, character m…
  - [Spline in Mathematics](https://en.wikipedia.org/wiki/Spline_%28mathematics%29)
  - [@Video@In-depth video about Splines by Freya Holmér](https://youtu.be/jvPPXbo87ds?si=JX_G-gS81tOwQwjf)
- **Hermite** `(layout)`
  - A Hermite curve is a cubic polynomial segment defined by its two endpoints and the tangent vectors at each endpoint. The tangent vectors control the direction and speed at which t…
  - [Hermite Interpolation](https://en.wikipedia.org/wiki/Hermite_interpolation)
- **Bezier** `(layout)`
  - A Bezier curve is defined by a set of control points where the first and last points lie on the curve and the intermediate points act as attractors that shape the path. Cubic Bezi…
  - [Bezier Curves for Your Games](http://devmag.org.za/2011/04/05/bzier-curves-a-tutorial/)
  - [Bezier Curves Explained](https://www.youtube.com/watch?v=pnYccz1Ha34)
- **Catmull-Rom** `(layout)`
  - A Catmull-Rom spline is a type of cubic spline that passes through all of its control points, making it convenient for path interpolation. Unlike Bezier curves, no separate tangen…
  - [Catmull Rom](https://gamedev.net/forums/topic/535895-catmull-rom-in-shmups/)
  - [Catmull Rom Spline - Game Development](https://gamedev.stackexchange.com/questions/47354/catmull-rom-spline-constant-speed)

## 6. Dynamics

Dynamics is the branch of physics that studies how forces cause objects to move and change velocity over time. In game physics, dynamics systems integrate Newton's laws to update rigid body positions, velocities, and angular states each simulation step. Accur…

  - [Game Mechanics & Game Dynamics: Gamification 101](https://www.gamify.com/gamification-blog/game-mechanics-game-dynamics-gamification-101)
  - [Unpacking Game Mechanics and Game Dynamics](https://maxlearn.info/blog/game-mechanics-and-game-dynamics/)
  - [Game Mechanics](https://en.wikipedia.org/wiki/Game_mechanics)

- **Moment of Inertia** `(layout)`
  - The moment of inertia is the rotational analog of mass, describing how resistant an object is to changes in its rotational motion. It depends on both the object's mass and how tha…
  - [Moment of Inertia](https://en.wikipedia.org/wiki/Moment_of_inertia)
- **Acceleration** `(layout)`
  - Acceleration is the rate of change of velocity over time, produced by a net force acting on an object according to Newton's second law. In game physics, acceleration is computed f…
  - [Simple Acceleration in Games](http://earok.net/sections/articles/game-dev/theory/simplified-acceleration-games)
- **Restitution** `(layout)`
  - Restitution, or the coefficient of restitution, describes how much kinetic energy is preserved after a collision between two objects. A value of 1 represents a perfectly elastic c…
  - [Restitution Property](https://gamedev.stackexchange.com/questions/49616/why-do-restitution-values-less-than-one-still-cause-infinite-bouncing-in-box2d)
- **Angular Velocity** `(layout)`
  - Angular velocity is the rate at which an object rotates, represented as a vector whose direction is the axis of rotation and whose magnitude is the rotation speed in radians per s…
  - [Angular Velocity](https://allenchou.net/2013/12/game-physics-motion-dynamics-fundamentals/)
  - [Understanding Angular Velocity](https://math.libretexts.org/Bookshelves/Precalculus/Book%3A_Trigonometry_%28Sundstrom_and_Schlicker%29/01%3A_The_Trigonometric_Functions/1.04%3A_Velocity_and_Angular_Velocity)
- **Buoyancy** `(layout)`
  - Buoyancy is the upward force exerted on an object submerged in a fluid, equal to the weight of the fluid displaced. In game physics, buoyancy is approximated by applying an upward…
  - [Buoyancy in Game Development](https://www.gamedeveloper.com/programming/water-interaction-model-for-boats-in-video-games-part-2)
- **Linear Velocity** `(layout)`
  - Linear velocity is the rate of change of an object's position over time, represented as a vector indicating speed and direction of movement. In rigid body simulation, linear veloc…
  - [Linear Velocity](https://byjus.com/physics/linear-velocity/)

## 7. Game Physics

Game physics simulates physical behavior in a game world, including rigid body dynamics, collision detection, constraints, and fluid or soft body effects. Physics engines abstract the mathematics of Newtonian mechanics into systems that update object position…

  - [Game Physics](https://en.wikipedia.org/wiki/Game_physics)
  - [Master Game Physics Today!](https://www.udemy.com/course/gamephysics/)

- **Joints** `(layout)`
  - Joints, also called constraints, connect two rigid bodies and restrict their relative motion to a defined set of degrees of freedom. Common joint types include hinge joints that a…
  - [Introduction to joints](https://docs.unity3d.com/Manual/Joints.html)
  - [Character Rigging for Video Games](https://game-ace.com/blog/character-rigging-for-video-games/)
  - [Joints in Unity](https://simonpham.medium.com/joints-in-unity-f9b602212524)
- **Force** `(layout)`
  - A force is a vector quantity that causes a change in an object's momentum when applied to it. In rigid body simulation, forces are accumulated each frame and integrated to produce…
  - [Physics for Game Dev](https://medium.com/@brazmogu/physics-for-game-dev-a-platformer-physics-cheatsheet-f34b09064558)
- **Friction** `(layout)`
  - Friction is the force that opposes relative motion between surfaces in contact. In game physics, two types are modeled: static friction, which prevents an object from starting to…
  - [Friction in Game Dev](https://medium.com/@originallearguy/rub-the-right-way-applying-friction-in-game-design-122bd98de69d)
  - [Friction](https://youtu.be/t1HWIoDUWXg?si=FmFsIGTSHpLS72vp)

## 8. Game Engine

A game engine is a software framework that provides the core systems needed to build and run games, including rendering, physics, audio, input handling, scripting, and asset management. Engines abstract away low-level platform details so developers can focus…

  - [Game Engine](https://en.wikipedia.org/wiki/Game_engine)
  - [Choosing a Game Engine is Easy!](https://www.youtube.com/watch?v=aMgB018o71U)

- **Unity 3D**
  - **Unity 3D** is a versatile, cross-platform game engine that supports the development of both 2D and 3D games. This game engine allows users to create a wide variety of games incl…
  - [Unity](https://unity.com/)
  - [Unity Engine for Video Games](https://unity.com/products/unity-engine)
  - [Creating a 3D Game](https://docs.unity3d.com/2021.2/Documentation/Manual/Quickstart3DCreate.html)
  - +1 more
- **Unreal Engine**
  - The **Unreal Engine** is a powerful game development engine created by Epic Games. Used by game developers worldwide, it supports the creation of high-quality games across multipl…
  - [Unreal Engine Documentation](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-5-4-documentation)
  - [Unreal Engine YouTube Channel](https://m.youtube.com/channel/UCBobmJyzsJ6Ll7UbfhI4iwQ)
  - [Unreal Source Discord](https://discord.gg/unrealsource)
  - +1 more
- **Native**
  - You don't necessarily have to use tools like Unreal, Unity3d, or Godot to make games. You can also use native languages like C++ or Rust to make games. However, you will have to d…
  - [Visit Dedicated C++ Roadmap](https://roadmap.sh/cpp)
  - [Visit Dedicated Rust Roadmap](https://roadmap.sh/rust)
  - [Learn Game Development with C++](https://learn.microsoft.com/en-us/cpp/overview/game-development-cpp?view=msvc-170)
  - +1 more
- **Godot**
  - Godot is an open-source, multi-platform game engine that is known for being feature-rich and user-friendly. It is developed by hundreds of contributors from around the world and s…
  - [Godot](https://godotengine.org/)
  - [Godot Documentation](https://docs.godotengine.org/en/stable/)
  - [godotengine/godot](https://github.com/godotengine/godot)
  - +3 more

## 9. Collision Detection

Collision detection is the process of determining when and where two objects in a simulation intersect or make contact. It is divided into broad phase, which quickly eliminates non-colliding pairs, and narrow phase, which computes exact contact geometry. The…

  - [Collision Detection in Games](https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_Breakout_game_pure_JavaScript/Collision_detection)

- **SAT**
  - The Separating Axis Theorem (SAT) is a method for detecting collisions between convex shapes. It works by testing a set of axes and checking whether the projections of two shapes…
  - [Separating Axis Theorem](https://dyn4j.org/2010/01/sat/)
  - [Collision Detection Using the Separating Axis Theorem](https://code.tutsplus.com/collision-detection-using-the-separating-axis-theorem--gamedev-169t)
- **CCD** `(layout)`
  - Continuous Collision Detection (CCD) prevents fast-moving objects from tunneling through thin geometry by testing for collisions along the entire swept path of an object between f…
  - [Continuous Collision Detection](https://docs.unity3d.com/Manual/ContinuousCollisionDetection.html)
- **Intersection**
  - Intersection tests determine whether two geometric shapes overlap in space. These tests are used throughout physics and rendering to answer questions like whether a ray hit a surf…
  - [Intersection Tests for Games](https://www.gamedeveloper.com/game-platforms/simple-intersection-tests-for-games)
  - [Intersection Geometry](https://www.petercollingridge.co.uk/tutorials/computational-geometry/line-line-intersections/)
- **GJK**
  - The **GJK algorithm** (Gilbert–Johnson–Keerthi) is a computational geometry algorithm that is widely used to detect collisions between convex objects in video games and simulation…
  - [Game Geometry - Math is Fun](https://en.wikipedia.org/wiki/Gilbert-Johnson-Keerthi_distance_algorithm)
  - [The GJK Algorithm](https://medium.com/@mbayburt/walkthrough-of-the-gjk-collision-detection-algorithm-80823ef5c774)
  - [GJK Algorithm Explanation & Implementation](https://www.youtube.com/watch?v=MDusDn8oTSE)
- **Narrow Phase** `(layout)`
  - Narrow phase collision detection performs precise geometric intersection tests between pairs of objects that the broad phase has flagged as potential collisions. It computes conta…
  - [Narrow Phase in Game Development](https://rocketbrush.com/blog/game-development-process-guide)
- **EPA**
  - The **EPA** (Expanding Polytope Algorithm) is an iterative algorithm used for calculating the penetration depth between two shapes in collision detection. It is commonly used in p…
  - [EPA: Collision response algorithm for 2D/3D - winter.dev](https://winter.dev/articles/epa-algorithm)
  - [EPA (Expanding Polytope Algorithm) - dyn4j](https://dyn4j.org/2010/05/epa-expanding-polytope-algorithm/)
- **Convexity**
  - Convexity describes the property of a shape where any line segment connecting two points inside the shape remains entirely inside it. Convex shapes are simpler to process in physi…
  - [Convexity in Game Development](https://www.gamedeveloper.com/game-platforms/understanding-convexity-in-ltv-modelling)
- **Broad Phase** `(layout)`
  - **Broad Phase Collision Detection** is the first step in the collision detection process. Its primary function is to identify which pairs of objects might potentially collide. Rat…
  - [Broad Phase Collision Detection](http://buildnewgames.com/broad-phase-collision-detection/)
- **Convex Hull**
  - A convex hull is the smallest convex shape that fully contains a set of points. In game development, convex hulls are generated from mesh vertices to produce physics colliders tha…
  - [Convex Decomposition for 3D](https://colin97.github.io/CoACD/)
- **Convex**
  - The term "convex" in game development relates primarily to shapes and collision detection within the gaming environment. A shape is convex if all line segments between any two poi…
  - [Convex in Game Development](https://dev.to/fkkarakurt/geometry-and-primitives-in-game-development-1og)
- **Convex Decomposition**
  - Convex decomposition breaks a concave mesh into a set of convex pieces that together approximate the original shape. This allows concave objects to be simulated in physics engines…
  - [Convex Decomposition for 3D](https://colin97.github.io/CoACD/)
- **Concave** `(layout)`
  - A concave shape has at least one surface that curves inward, meaning a line segment between two interior points may pass outside the boundary. Concave meshes cannot be used direct…
  - [What is Concave Shape?](https://dev.to/fkkarakurt/geometry-and-primitives-in-game-development-1og)
- **OBB** `(layout)`
  - An OBB (Oriented Bounding Box) is a rectangular bounding volume that can rotate freely to match the orientation of the object it encloses. Compared to an AABB, an OBB typically pr…
  - [OBB vs OBB Collision Detection](https://gamedev.stackexchange.com/questions/25397/obb-vs-obb-collision-detection)
  - [Oriented Bounding Box](https://gamedev.stackexchange.com/questions/49041/oriented-bounding-box-how-to)
- **AABB**
  - An AABB (Axis-Aligned Bounding Box) is a rectangular bounding volume whose edges are always aligned with the world coordinate axes. It is one of the simplest and fastest bounding…
  - [Axis-Aligned Bounding Box](https://gdbooks.gitbooks.io/3dcollisions/content/Chapter1/aabb.html)
- **Bounding Volume**
  - `Bounding Volume` is a simple shape that fully encompasses a more complex game model. It is less expensive to check for the intersection of bounding volumes when compared to check…
  - [Collision Detection in 3D Games](https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_collision_detection)
  - [Visualizing Bounding Volume](https://www.haroldserrano.com/blog/visualizing-the-boundary-volume-hierarchy-collision-algorithm)

## 10. Programming Languages

Programming languages are the tools used to implement game logic, engine systems, and tooling. Different languages suit different parts of game development: C++ for performance-critical engine code, C# for scripting in Unity, Python for tools, and Rust for sy…

  - [Visit Dedicated C++ Roadmap](https://roadmap.sh/cpp)
  - [Visit Dedicated Rust Roadmap](https://roadmap.sh/rust)
  - [Visit Dedicated Java Roadmap](https://roadmap.sh/java)
  - [Learn Game Development with C++](https://learn.microsoft.com/en-us/cpp/overview/game-development-cpp?view=msvc-170)
  - +1 more

- **C / C++**
  - C and C++ are the dominant languages for game engine development and performance-critical game code. C++ offers object-oriented features, templates, and direct memory management,…
  - [C Programming Language](https://en.wikipedia.org/wiki/C_%28programming_language%29)
  - [C++ Programming Language](https://en.wikipedia.org/wiki/C%2B%2B)
- **Python** `(layout)`
  - Python is a high-level, dynamically typed language used in game development primarily for tooling, automation, and scripting. Its readable syntax and large standard library make i…
  - [Visit Dedicated Python Roadmap](https://roadmap.sh/python)
  - [Python](https://www.python.org/)
  - [Python Documentation](https://www.python.org/doc/)
- **Computer Animation** `(layout)`
  - Computer animation covers techniques for producing motion in 3D scenes, including skeletal animation, blend shapes, procedural animation, and physics-based simulation. In games, a…
  - [Computer Animation](https://www.adobe.com/uk/creativecloud/animation/discover/computer-animation.html)
  - [What is Computer Animation?](https://unity.com/topics/what-is-computer-animation)
- **Color** `(layout)`
  - Color in computer graphics is represented using color models such as RGB, HSV, and CIELAB, each suited to different tasks. Understanding color spaces, gamma correction, and the di…
  - [Pixar in a Box - Color](https://www.khanacademy.org/computing/pixar/animate/ball/v/intro-animation)

## 11. Computer Graphics

Computer graphics is the field concerned with generating and manipulating visual content using computers. In game development it covers rendering techniques, shading, geometry processing, and the mathematical foundations behind producing images from 3D scenes…

  - [Introduction to Computer Graphics](https://open.umn.edu/opentextbooks/textbooks/420)
  - [How do Video Game Graphics Work?](https://www.youtube.com/watch?v=C8YtdC8mxTU)

- **Ray Tracing**
  - Ray tracing is a rendering technique that simulates light by tracing paths from the camera through each pixel into the scene, calculating intersections with geometry and recursive…
  - [Nvidia GeForce RTX](https://www.nvidia.com/en-us/geforce/rtx/)
  - [What is Ray Tracing?](https://www.pcmag.com/how-to/what-is-ray-tracing-and-what-it-means-for-pc-gaming)
- **Visual Perception** `(layout)`
  - Visual perception in graphics refers to how the human visual system interprets rendered images, including sensitivity to contrast, color, motion, and depth. Rendering techniques a…
  - [Visual Psychology and Perception](https://www.gamedeveloper.com/design/it-s-all-in-your-mind-visual-psychology-and-perception-in-game-design)
  - [Expanding the Video Game Concept](https://link.springer.com/chapter/10.1007/978-3-030-45545-3_7)
- **Rasterization**
  - Rasterization is the standard rendering technique used in real-time graphics, where 3D geometry is projected onto a 2D screen and filled with pixel colors based on shading calcula…
  - [3D Rendering Rasterization](https://www.techspot.com/article/1888-how-to-3d-rendering-rasterization-ray-tracing/)
- **Tone Reproduction** `(layout)`
  - Tone reproduction, also called tone mapping, is the process of converting high dynamic range (HDR) scene luminance values into the limited range that a display can show. Since rea…
  - [Tone Mapping](https://graphics-programming.org/resources/tonemapping/index.html)
  - [Sound Design for Video Games](https://www.gamedeveloper.com/audio/sound-design-for-video-games-a-primer)
- **Graphics Pipeline**
  - The graphics pipeline is the sequence of stages that transforms 3D geometry into a final 2D image on screen. It includes stages like vertex processing, rasterization, fragment sha…
  - [Graphics Pipelines](https://www.cs.cornell.edu/courses/cs4620/2020fa/slides/11pipeline.pdf)
  - [Definition of Graphics Pipeline](https://www.pcmag.com/encyclopedia/term/graphics-pipeline)
- **Shadow Map** `(layout)`
  - A shadow map is a depth texture rendered from the light's point of view, used to determine which parts of the scene are in shadow when rendering from the camera. Each fragment is…
  - [Shadow Mapping Techniques](https://dev.to/hayyanstudio/shadow-mapping-techniques-implementing-shadows-in-3d-scenes-using-shadow-mapping-46hl/)
  - [A Beginner's Guide to Shadow Mapping](https://gamedev.net/blog/2080/entry-2261232-shadow-mapping-part-1-pcf-and-vsms/)
- **Light Source** `(layout)`
  - A light source in 3D rendering is an entity that emits light and contributes to the illumination of the scene. Different light types produce different shading and shadow character…
  - [The Art of Game Lighting](https://3dskillup.com/effective-lighting-for-games/)
  - [Lightning Game Environments](https://cgcookie.com/posts/art-of-lighting-game-environments)
- **Sampling**
  - Sampling in graphics refers to how discrete values are taken from continuous signals such as textures or light distributions. Aliasing artifacts appear when a scene contains detai…
  - [Textures and Sampling](https://cglearn.eu/pub/computer-graphics/textures-and-sampling)
- **2D** `(layout)`
  - 2D Game Development involves creating games in a two-dimensional plane, utilizing flat graphics and typically making use of x and y coordinates. From classic arcade games of the ’…
  - [2D and 3D Game Development](https://hireindiandevelopers.medium.com/2d-and-3d-game-development-a-comprehensive-guide-7d22c4fdd706)
  - [How to Make a 2D Game](https://gamemaker.io/en/blog/how-to-make-a-2d-game)
- **Cube** `(layout)`
  - In computer graphics, "cube" in the context of shadows often refers to using a cube-shaped object to visualize the concept of a "shadow volume." Imagine a light source shining on…
  - [Draw a Cube](https://dev-tut.com/2022/unity-draw-a-debug-cube/)
- **Directional** `(layout)`
  - Directional light simulates a distant light source like the sun. It has only a direction, not a specific position, meaning its light rays are parallel and cast consistent shadows…
  - [Directional Light](https://www.a23d.co/blog/difference-between-albedo-and-diffuse-map/)
- **Shader**
  - Shaders are a type of software used in 3D computer graphics. They are utilized to render quality visual effects by making calculations and transformations on image data. Also, a s…
  - [What Are Shaders in Video Games?](https://www.gamedesigning.org/learn/shaders/)
  - [A Beginner's Guide to Coding Graphics Shaders](https://gamedevelopment.tutsplus.com/a-beginners-guide-to-coding-graphics-shaders--cms-23313t)
- **Cascaded** `(layout)`
  - Cascaded usually refers to cascaded shadow maps, a technique for rendering realistic shadows over a large area.
  - [Cascading Shadows](https://www.gamedev.net/forums/topic/632574-cascading-shadow-maps-best-approach-to-learn/4988720/)
- **Infinite** `(layout)`
  - Infinite refers to concept that deals with rendering scenes or objects that extend beyond the visible boundaries of the screen. This is crucial for creating immersive environments…
  - [Unlocking Infinite Worlds In Gaming](https://sdlccorp.com/post/procedural-generation-unlocking-infinite-worlds-in-gaming/)
  - [Creating Infinite Game Worlds](https://medium.com/@lemapp09/beginning-game-development-creating-infinite-game-worlds-56f8a2ad5ae5)
- **HLSL** `(layout)`
  - HLSL (High-Level Shader Language) is the shader programming language used with DirectX. It compiles to GPU bytecode and supports all shader stages including vertex, pixel, compute…
  - [HLSL](https://en.wikipedia.org/wiki/High-Level_Shader_Language)
  - [Comparison of HLSLs](https://docs.vulkan.org/guide/latest/high_level_shader_language_comparison.html)
- **GLSL** `(layout)`
  - GLSL (OpenGL Shading Language) is the shader language for OpenGL and Vulkan (via SPIR-V compilation). It follows a C-like syntax and supports vertex, fragment, geometry, tessellat…
  - [GLSL Shaders](https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_on_the_web/GLSL_Shaders)
- **SPIR-V** `(layout)`
  - `SPIR-V` is a binary intermediate language for graphics and computation kernels, which is defined by the Khronos Group. This programming language has been largely adopted and used…
  - [SPIR Overview - The Khronos Group Inc](https://www.khronos.org/spir/)
  - [SPIR-V - OpenGL Wiki - The Khronos Group](https://www.khronos.org/opengl/wiki/SPIR-V)
- **DirectX** `(layout)`
  - **DirectX** is a collection of Application Programming Interfaces (APIs) developed by Microsoft to handle tasks related to multimedia, especially game programming and video, on Mi…
  - [Microsoft's DirectX](https://visualstudio.microsoft.com/vs/features/directx-game-dev/)
  - [Learn DirectX](https://learn.microsoft.com/en-us/shows/introduction-to-c-and-directx-game-development/)
- **OpenGL** `(layout)`
  - OpenGL is a cross-platform graphics API that provides a high-level interface for 2D and 3D rendering. It has been widely used in games and applications since the 1990s but has lar…
  - [Open Graphics Library](https://www.opengl.org/)
  - [OpenGL Libraries](https://www.opengl.org/sdk/libs/)
  - [OpenGL Tutorials](https://youtube.com/playlist?list=PLPaoO-vpZnumdcb4tZc4x5Q-v7CkrQ6M-&si=Mr71bYJMgoDhN9h-)
- **Vulkan** `(layout)`
  - Vulkan is a low-level, cross-platform graphics API developed by the Khronos Group. It offers explicit control over GPU memory, synchronization, and command submission, reducing dr…
  - [Vulkan](https://www.vulkan.org/)
  - [What is Vulkan?](https://docs.vulkan.org/guide/latest/what_is_vulkan.html)
  - [Vulkan Driver Support](https://developer.nvidia.com/vulkan-driver)
- **Reflection** `(layout)`
  - Reflection describes how light bounces off a surface back toward the viewer. In real-time rendering, reflections are approximated using techniques like cube maps, screen-space ref…
  - [Rendering Perfect Reflections](https://developer.nvidia.com/blog/rendering-perfect-reflections-and-refractions-in-path-traced-games/)
  - [How Can We Use Reflection in Game Development?](https://www.youtube.com/watch?v=R1A86lZ8myQ)
- **Diffuse**
  - In the world of 3D rendering and game development, "diffuse" refers to diffuse lighting or diffuse reflection. It's a key concept in making objects look three-dimensional and real…
  - [Difference Between Albedo and Diffuse Map](https://www.a23d.co/blog/difference-between-albedo-and-diffuse-map/)
  - [Complete Guide to Learn Texture Styles](https://cgobsession.com/complete-guide-to-texture-map-types/)

## 12. Graphics API

A graphics API is a software interface that allows applications to communicate with the GPU to submit rendering commands, manage resources, and control the rendering pipeline. Modern low-level APIs like Vulkan, DirectX 12, and Metal give developers more expli…

  - [Graphics API in Unity](https://docs.unity3d.com/2022.3/Documentation/ScriptReference/PlayerSettings.SetGraphicsAPIs.html)

- **Texture** `(layout)`
  - Textures are 2D images applied to 3D surfaces to provide color, detail, or surface data like roughness and normals. They are sampled by shaders during rendering using UV coordinat…
  - [Textures and Materials](https://gamedevinsider.com/making-games/game-artist/texturing-and-materials/)
  - [How Nintendo Textures Work](https://www.youtube.com/watch?v=WrCMzHngLxI)
  - [How Pixar Textures work](https://www.youtube.com/watch?v=o_I6jxlN-Ck)
- **Fog** `(layout)`
  - Fog in game development refers to a visual effect used to simulate atmospheric conditions and enhance the depth perception in a game environment. It creates a gradient of visibili…
  - [Fog - Graphics and GPU Programming](https://gamedev.net/reference/articles/article677.asp)
- **Frustum Culling** `(layout)`
  - Frustum culling is a standard practice in computer graphics, used in virtually all games to optimize performance by not rendering objects outside of your field of view. Think of y…
  - [Frustum Culling](https://gamedev.net/tutorials/programming/general-and-gameplay-programming/frustum-culling-r4613/)
  - [Frustum Culling - Game Optimization 101 - Unreal Engine](https://www.youtube.com/watch?v=Ql56s1erTMI)
- **Specular** `(layout)`
  - `Specular` reflections are mirror-like reflections. In these cases, the rays of light are reflected, more than they are absorbed. The angle of incidence is equal to the angle of r…
  - [Specular Reflections - Wiki](https://en.wikipedia.org/wiki/Specular_reflection)
  - [Specular Reflection - Regular Reflection, Mirrors, Diffuse Reflection](https://www.rp-photonics.com/specular_reflection.html)
  - [Specular Reflection](https://www.youtube.com/watch?v=2cFvJkc4pQk)
- **Bump** `(layout)`
  - Bump mapping is a technique that perturbs surface normals at the pixel level to create the illusion of small-scale surface detail without adding geometry. The original method stor…
  - [Bump Maps](https://developer.valvesoftware.com/wiki/Bump_map)
  - [Normals, Normal maps and Bump maps](https://www.youtube.com/watch?v=l5PYyzsZED8)
  - [Bump, normal and displacement](https://www.youtube.com/watch?v=43Ilra6fNGc)
- **Light** `(layout)`
  - Light refers to a visual representation of illumination in a 3D environment. It is used to simulate the way light behaves in the real world, adding depth, volume, and realism to o…
  - [Lightning in Game Environments](https://medium.com/my-games-company/using-light-and-color-in-game-development-a-beginners-guide-400edf4a7ae0)
  - [The Art of Game Lighting](https://3dskillup.com/effective-lighting-for-games/)
- **OpenGL ES** `(layout)`
  - OpenGL ES (Open Graphics Library for Embedded Systems) is a subset of the OpenGL specification designed specifically for mobile and embedded devices, such as smartphones, tablets,…
  - [LVGL — Light and Versatile Embedded Graphics Library](https://lvgl.io/)
  - [Embedded Lighting](http://embeddedlightning.com/ugui/)
- **Metal** `(layout)`
  - Metal is Apple's low-level graphics and compute API for iOS, macOS, iPadOS, and tvOS. It provides direct access to the GPU with minimal driver overhead and integrates tightly with…
  - [Metal Documentation](https://developer.apple.com/metal/)

## 13. Game AI

Game AI is a subfield of artificial intelligence (AI) that is used to create video game characters that act and react like real human players. Game AI is used in a variety of video games, from simple puzzle games to complex strategy games. Game AI can be used…

  - [Game AI](https://medium.com/@alidrsn/game-development-with-ai-strategy-tools-and-examples-7ae77257c062)
  - [AI Game Development](https://modl.ai/ai-game-development/)

- **Decision Making**
  - Decision making in game AI governs how an NPC chooses what action to take based on its current state and environment. The goal is to produce behavior that appears intelligent and…
  - [Decision Making in Game Development](https://www.cgspectrum.com/blog/game-design-decision-making-troy-dunniway)
- **Movement** `(layout)`
  - Movement in game AI covers how characters navigate and move through the game world. This includes steering behaviors for local movement, pathfinding for navigating around obstacle…
  - [Movement in Games](https://www.gamedeveloper.com/design/analyzing-core-character-movement-in-3d)
- **Decision Tree** `(layout)`
  - A decision tree is a hierarchical structure where each node tests a condition and branches to different subtrees based on the result. In game AI, decision trees are used to encode…
  - [@articleDecision Tree](https://www.gamedeveloper.com/programming/behavior-trees-for-ai-how-they-work)
  - [What is a Decision Tree?](https://www.youtube.com/watch?v=bmP4ppe_-cw)
- **State Machine** `(layout)`
  - A finite state machine (FSM) is a model where an entity can exist in one of a finite set of states and transitions between states based on defined conditions. In game AI, FSMs con…
  - [State Machines in Games](https://gamedev.net/tutorials/_/technical/game-programming/state-machines-in-games-r2982/)
- **Behavior Tree** `(layout)`
  - A behavior tree is a hierarchical control structure used to define complex NPC behaviors through composable nodes. Internal nodes like sequences, selectors, and decorators control…
  - [Open Behavior Tree](https://sterberino.github.io/open-behavior-trees-documentation/index.html)
  - [Unreal Engine 5 Tutorial - AI Part 2: Behavior Tree](https://www.youtube.com/watch?v=hbHqv9ov8IM&list=PL4G2bSPE_8uklDwraUCMKHRk2ZiW29R6e&index=3&t=16s)

## 14. Game AI

Game AI is a subfield of artificial intelligence (AI) that is used to create video game characters that act and react like real human players. Game AI is used in a variety of video games, from simple puzzle games to complex strategy games. Game AI can be used…

  - [Game AI](https://medium.com/@alidrsn/game-development-with-ai-strategy-tools-and-examples-7ae77257c062)
  - [AI Game Development](https://modl.ai/ai-game-development/)

- **Learning** `(layout)`
  - Machine Learning is a field of study that gives computers the ability to learn without being explicitly programmed. It is a branch of artificial intelligence based on the idea tha…
  - [Machine Learning - Wiki](https://en.wikipedia.org/wiki/Machine_learning)
  - [Machine Learning Explained](https://mitsloan.mit.edu/ideas-made-to-matter/machine-learning-explained)
- **AB Pruning** `(layout)`
  - Alpha-beta pruning is an optimization of the minimax algorithm that eliminates branches of the game tree that cannot influence the final decision. It maintains two values, alpha a…
  - [AB Pruning](https://en.wikipedia.org/wiki/Alpha-beta_pruning)
  - [Alpha-Beta Pruning: A Deep Dive into its History](https://dev.to/vedantasati03/alpha-beta-pruning-a-deep-dive-into-its-history-implementation-and-functionality-4ojf)
- **Fuzzy Logic** `(layout)`
  - Fuzzy logic allows AI systems to work with degrees of truth rather than binary true/false values. In games, it is used to make NPC decision-making more gradual and natural, for ex…
  - [Fuzzy Login in Games](https://www.michelepirovano.com/pdf/fuzzy_ai_in_games.pdf)
- **Deep Learning** `(layout)`
  - Deep learning uses neural networks with many layers to learn hierarchical representations of data. In game development, deep learning is applied to tasks like AI game agents, proc…
  - [Deep Learning](https://en.wikipedia.org/wiki/Deep_learning)
  - [Deep Learning Book](https://www.deeplearningbook.org/)
  - [Introduction to Deep Learning](https://www.ibm.com/topics/deep-learning)
  - +1 more
- **MCTS** `(layout)`
  - Monte Carlo Tree Search (MCTS) is a search algorithm that builds a game tree by randomly simulating game play-outs and using the results to guide further exploration. It balances…
  - [MCTS Algorithm](https://en.wikipedia.org/wiki/Monte_Carlo_tree_search/)
- **Markov System** `(layout)`
  - A Markov system in game AI models behavior as a set of states with probabilistic transitions between them. At each step, the system transitions to the next state based on probabil…
  - [Markov System](https://towardsdatascience.com/modeling-games-with-markov-chains-c7b614731a7f)
  - [Using Markov Chain in Game Development](https://www.gamedeveloper.com/design/advanced-math-in-game-design-random-walks-and-markov-chains-in-action)
- **Goal Oriented Behavior** `(layout)`
  - Goal oriented behavior in game development refers to the artificial intelligence algorithms employed that give non-player characters (NPCs) the ability to make decisions based on…
  - [Goal Oriented Action Planning](https://duckduckgo.com/?q=Goal%20Oriented%20Behaviorin%20Game%20Dev+site:www.gamedeveloper.com)

## 15. Advanced Rendering

Advanced rendering covers techniques that go beyond standard rasterization to produce more realistic or visually sophisticated output. This includes physically based rendering, global illumination, ray tracing, and post-processing effects. These techniques re…

  - [Advanced Rendering](https://www.advances.realtimerendering.com/)
  - [Advances in Real Time Rendering](https://www.advances.realtimerendering.com/s2024/index.html)

- **Physically-Based Rendering**
  - Physically-based rendering (PBR) is a shading approach that models the interaction of light with surfaces based on physical principles such as energy conservation and the Fresnel…
  - [Physically-Based Rendering](https://dev.epicgames.com/community/learning/tutorials/Yx3q/unreal-engine-physically-based-rendering-pbr-explained-in-depth)
- **Real-Time Ray Tracing**
  - Real-time ray tracing uses dedicated hardware acceleration, such as NVIDIA RTX or AMD RDNA ray tracing cores, to trace rays into the scene at interactive frame rates. It enables e…
  - [Nvidia RTX Real-Time Ray Tracing](https://blogs.nvidia.com/blog/rtx-real-time-ray-tracing/)
  - [What is Real-Time Ray Tracing?](https://www.unrealengine.com/en-US/explainers/ray-tracing/what-is-real-time-ray-tracing)
- **Microsurface Scattering**
  - Microsurface scattering describes how light interacts with the microscopic irregularities of a surface, which are too small to model with geometry but affect the overall reflectan…
  - [Subsurface Rendering](https://gamedev.net/forums/topic/600708-subsurface-scattering/)
  - [Real Time Sub Surface Rendering](https://therealmjp.github.io/posts/sss-intro/)
  - [Types of Subsurface Scattering](https://www.youtube.com/watch?v=GkjvYSbGHg4)
- **DirectX Ray Tracing**
  - DirectX Raytracing (DXR) is Microsoft's extension to Direct3D 12 that exposes hardware ray tracing capabilities through a set of new pipeline stages and shader types including ray…
  - [DirectX Ray Tracing](https://developer.nvidia.com/blog/introduction-nvidia-rtx-directx-ray-tracing/)
  - [DX12 Ray Tracing](https://developer.nvidia.com/blog/dx12-raytracing-tutorials/)
  - [Announcing Microsoft DirectX Ray Tracing](https://devblogs.microsoft.com/directx/announcing-microsoft-directx-raytracing/)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Other side boxes

- **Center of Mass**
  - The center of mass is the average position of all the mass in an object, weighted by each part's mass. In rigid body simulation, forces applied at the center of mass produce pure…
- **Sort and Sweep**
  - Sort and sweep, also called sweep and prune, is a broad-phase collision detection technique. Objects' bounding volumes are projected onto one or more axes, and the projections are…
- **Spatial Partitioning**
  - Spatial partitioning divides a scene into regions to accelerate queries like collision detection, ray casting, and visibility culling. By organizing objects into a structure that…
- **DBVT**
  - A DBVT (Dynamic Bounding Volume Tree) is a variant of BVH designed for scenes where objects move frequently. Rather than rebuilding the entire tree on each frame, a DBVT supports…
- **BVH**
  - A BVH (Bounding Volume Hierarchy) is a tree structure where leaf nodes contain individual objects and each internal node contains a bounding volume that encloses all its children.…
- **Stencil Shadow**
  - Stencil shadows, also called shadow volumes, are a technique where the shadow boundary of an object is extruded into a volume and used to mark shadowed pixels in the stencil buffe…
- **Lighting and Shadow**
  - Lighting and shadow systems determine how light sources illuminate a scene and how objects block that light to cast shadows. Real-time engines use a combination of dynamic lights,…
- **Spotlights**
  - Spotlights are a common type of light in computer graphics and games that mimic the behavior of real-world spotlights. They offer a range of parameters to adjust their behavior, s…
- **Point Lights**
  - Point lights are one of the most common types of lights used in computer graphics and games. They resemble real-world light bulbs, emitting light uniformly in all directions. Thes…
- **Visibility and Occlusion**
  - Visibility and occlusion systems determine which parts of a scene are visible from the camera and which are hidden behind other geometry. These systems are used to skip rendering…
- **Occluder**
  - An occluder is a piece of geometry that blocks the view of objects behind it. In occlusion culling systems, occluders are used to test whether other objects are hidden and can the…
- **Culling**
  - **Culling** is a performance optimization strategy employed in game development to improve efficiency and speed. Culling helps in reducing the rendering workload by eliminating th…
- **Clipping**
  - Culling is the process of eliminating geometry that does not need to be rendered, either because it is outside the view frustum, occluded by other objects, or facing away from the…
- **Polygon**
  - In computer graphics and game development, a polygon is a 2D or 3D shape composed of a set of vertices connected by edges. Polygons are used to represent objects, characters, and…
- **Polyhedron**
  - In computer graphics and game development, a polyhedron is a 3D shape composed of a set of polygons that enclose a volume. Polyhedra are used to represent objects, characters, and…
- **Shadow**
  - Shadows play a crucial role in enhancing the realism and depth of scenes in video games. They help to create a more immersive experience by simulating how light interacts with obj…
- **Board Game**
  - Board game AI refers to techniques for building agents that play turn-based strategy games like chess, checkers, Go, and similar abstractions. These games have well-defined rules…
- **Minimax**
  - `Minimax` is an artificial intelligence (AI) decision-making algorithm mainly used in decision making and game theory, particularly for two player zero-sum games. It formulates a…
- **Conservation of Energy**
  - Translucency and transparency describe different ways light passes through a material. Transparent materials allow light to pass through without scattering, like glass, while tran…
- **Vulkan Ray Tracing**
  - Vulkan Ray Tracing is the Khronos Group's extension to Vulkan that exposes hardware-accelerated ray tracing across platforms. It uses the same shader stage model as DXR and suppor…
- **Conservation of Energy**
  - Conservation of energy in rendering means that a surface cannot reflect more light than it receives. PBR shading models enforce this principle by ensuring that the sum of diffuse…
- **OptiX**
  - OptiX is NVIDIA's GPU-accelerated ray tracing API and SDK, designed for high-performance offline and real-time ray tracing on CUDA-capable hardware. It provides a programmable pip…
- **Metallicity**
  - Metallicity, also called metalness, is a PBR material parameter that describes whether a surface behaves like a metal or a dielectric. Metals have no diffuse component and highly…

### Getting deeper

- **C Sharp**
  - C# is a statically typed, object-oriented language developed by Microsoft and used as the primary scripting language in Unity. It runs on the .NET runtime and features garbage col…
- **Rust**
  - Rust is a systems programming language focused on memory safety and performance without a garbage collector. In game development, Rust is used for engine components, tools, and in…
- **GDScript**
  - GDScript is the primary scripting language for the Godot game engine, designed to be easy to learn and tightly integrated with the engine's node system. Its syntax resembles Pytho…
- **Rendering Equation**
  - The rendering equation, introduced by Kajiya in 1986, describes the total light leaving a surface point in a given direction as the sum of emitted light and incoming light reflect…

### Maximise your skills

- **Mapping**
  - Mapping in graphics refers to techniques that apply 2D images or data to 3D surfaces to add detail without increasing geometry count. Texture mapping, normal mapping, parallax map…
- **Parallax**
  - Parallax mapping is an enhancement over bump and normal mapping that offsets UV coordinates based on a height map and the viewing angle, giving surfaces a greater sense of depth.…
- **WebGL**
  - WebGL is a JavaScript API for rendering 2D and 3D graphics in a browser using the GPU, based on OpenGL ES 2.0 and 3.0. It runs without plugins and is supported in all major browse…
- **Horizon**
  - In graphics, the horizon refers to a horizontal line that represents the visual boundary where the sky meets the earth or a flat surface, such as the ocean. It's a fundamental con…
- **Naive Bayes Classifier**
  - A Naive Bayes classifier is a probabilistic model that predicts class membership based on Bayes' theorem with the assumption that features are conditionally independent. In games,…
- **Decision Learning**
  - Decision learning refers to machine learning approaches that train models to make sequential choices, often in the form of learned decision trees or policy networks. In game conte…
- **Reinforcements Learning**
  - Reinforcement learning (RL) trains an agent to maximize a cumulative reward signal by taking actions in an environment and observing the results. In games, RL has been used to tra…
- **Decision Tree Learning**
  - Decision tree learning is a supervised machine learning method that builds a tree model from labeled training data by recursively splitting the data on the most informative featur…
- **Artificial Neutral Network**
  - An artificial neural network (ANN) is a computational model loosely inspired by biological neurons, consisting of layers of interconnected units that process input signals and pro…
