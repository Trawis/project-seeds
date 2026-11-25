using Library;

if (Greeting.For(" Ada ") != "Hello, Ada!")
	throw new InvalidOperationException("Greeting format mismatch.");

try
{
	Greeting.For(" ");
	throw new InvalidOperationException("Blank input was accepted.");
}
catch (ArgumentException)
{
	Console.WriteLine("Library smoke checks passed.");
}
