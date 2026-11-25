namespace Desktop;

internal sealed class MainForm : Form
{
	public MainForm()
	{
		Text = "Desktop App";
		StartPosition = FormStartPosition.CenterScreen;
		ClientSize = new Size(640, 400);
		Controls.Add(new Label
		{
			Dock = DockStyle.Fill,
			Text = "Ready",
			TextAlign = ContentAlignment.MiddleCenter,
		});
	}
}
