/****** Object:  Table [dbo].[TablePrettyNames]    Script Date: 7/10/2024 4:17:15 PM ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[TablePrettyNamesBackup_10072024](
	[table_name] [nvarchar](50) NOT NULL,
	[column_name] [nvarchar](50) NOT NULL,
	[pretty_name] [nvarchar](50) NOT NULL,
PRIMARY KEY CLUSTERED 
(
	[table_name] ASC,
	[column_name] ASC
)WITH (STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
) ON [PRIMARY]
GO

INSERT [dbo].[TablePrettyNamesBackup_10072024] SELECT * FROM [dbo].[TablePrettyNames];
GO

-- CREATE TABLE WITH DATA (It will not copy any indices, constraints, etc. Just the structure and data).
-- SELECT * INTO [dbo].[TablePrettyNamesBackup_10072024] FROM dbo.TablePrettyNames;