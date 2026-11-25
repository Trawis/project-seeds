var name = args.Length == 0 ? "World" : args[0].Trim();
if (name.Length == 0)
{
	Console.Error.WriteLine("Name must not be empty.");
	return 2;
}

Console.WriteLine($"Hello, {name}!");
return 0;
