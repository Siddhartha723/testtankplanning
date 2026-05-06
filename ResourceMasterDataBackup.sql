/****** Object:  Table [dbo].[ResourceMasterData]    Script Date: 7/10/2024 4:25:06 PM ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[ResourceMasterDataBackup_10072024](
	[resource_id] [nvarchar](50) NOT NULL,
	[resource_name] [nvarchar](max) NOT NULL,
	[open_from] [char](8) NULL,
	[open_to] [char](8) NULL,
	[resource_type] [nvarchar](50) NOT NULL,
	[capacity_m3] [float] NULL,
	[hours_before_cip] [float] NULL,
	[color_code] [nvarchar](50) NOT NULL,
	[sort_key] [int] NOT NULL,
	[add_separator_line] [bit] NOT NULL,
	[process_step_type] [int] NULL,
PRIMARY KEY CLUSTERED 
(
	[resource_id] ASC
)WITH (STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
) ON [PRIMARY] TEXTIMAGE_ON [PRIMARY]
GO

ALTER TABLE [dbo].[ResourceMasterDataBackup_10072024]  WITH CHECK ADD FOREIGN KEY([color_code])
REFERENCES [dbo].[ColorCodes] ([color_code])
GO

ALTER TABLE [dbo].[ResourceMasterDataBackup_10072024]  WITH CHECK ADD FOREIGN KEY([process_step_type])
REFERENCES [dbo].[ProcessStepTypes] ([step_id])
GO


INSERT [dbo].[ResourceMasterDataBackup_10072024] SELECT * FROM [dbo].[ResourceMasterData];
GO

-- CREATE TABLE WITH DATA (It will not copy any indices, constraints, etc. Just the structure and data).
-- SELECT * INTO [dbo].[ResourceMasterDataBackup_10072024] FROM dbo.ResourceMasterData;