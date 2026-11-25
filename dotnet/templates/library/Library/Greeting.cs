namespace Library;

/// <summary>Provides a sample reusable API.</summary>
public static class Greeting
{
	/// <summary>Formats a greeting for a nonblank name.</summary>
	/// <exception cref="ArgumentException">The name is blank.</exception>
	public static string For(string name)
	{
		ArgumentException.ThrowIfNullOrWhiteSpace(name);
		return $"Hello, {name.Trim()}!";
	}
}
